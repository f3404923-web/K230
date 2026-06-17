#
# Behaviour Detection System - Main Entry
# CANMV K230 / MicroPython
# 功能：检测行人低头看手机行为，触发语音报警
#
import time
import gc
import sys

import config
from camera import Camera
from detector import PersonDetector
from tracker import Tracker
from pose import HeadPoseAnalyzer
from behavior import BehaviorStateMachine
from voice import VoiceAlert
from logger import log_info, log_warn, log_error, log_fatal, shutdown as log_shutdown, init as log_init
from wdg import Watchdog


# ===== 全局变量 =====
_watchdog = Watchdog()
_boot_count = 0


def _load_boot_count():
    """从文件系统读取开机次数（用于追踪异常重启）"""
    global _boot_count
    try:
        with open("/sd/boot_count.txt", "r") as f:
            _boot_count = int(f.read().strip())
    except (OSError, ValueError):
        _boot_count = 0
    _boot_count += 1
    try:
        with open("/sd/boot_count.txt", "w") as f:
            f.write(str(_boot_count))
    except OSError:
        pass


def _check_memory():
    """检查内存使用率，超过阈值时报警"""
    try:
        alloc = gc.mem_alloc()
        free = gc.mem_free()
        total = alloc + free
        if total > 0:
            usage = alloc * 100 // total
            if usage >= config.MEMORY_WARN_THRESHOLD:
                log_warn("MEM", "Memory high: {}% ({}KB/{}KB)".format(
                    usage, alloc // 1024, total // 1024))
        return alloc, free, total
    except Exception:
        return 0, 0, 0


def init_display():
    """
    初始化 LCD 显示（可选功能）

    Returns:
        初始化成功返回 True，否则返回 False（无 LCD 硬件）
    """
    try:
        from media.display import Display, DisplayType
        Display.init(DisplayType.LCD)
        return True
    except ImportError:
        return False


def fatal_reboot(tag, message, exception=None):
    """
    记录致命错误并重启系统
    Args:
        tag: 模块标签
        message: 错误描述
        exception: 异常对象（可选）
    """
    log_fatal(tag, message, exception)
    log_info("MAIN", "System will reboot in 1 second...")
    time.sleep_ms(1000)
    # 停止喂狗，让看门狗超时触发硬件重启（双保险）
    # 同时尝试直接软件重启
    try:
        import machine
        machine.reset()
    except ImportError:
        pass
    # 如果 reset 失败，无限循环等待看门狗
    while True:
        time.sleep_ms(10000)


def main():
    """系统主入口：初始化各模块后进入主循环"""
    log_info("MAIN", "System booting... (boot_count={})".format(_boot_count))

    # ===== 初始化 MediaManager（K230 media pipeline 必需）=====
    try:
        from media.media import MediaManager
        MediaManager.init()
        log_info("MAIN", "MediaManager initialized")
    except ImportError as e:
        fatal_reboot("MAIN", "MediaManager init failed", e)
        return

    # ===== 初始化看门狗 =====
    if config.WATCHDOG_ENABLED:
        wdg_ok = _watchdog.start()
        if wdg_ok:
            log_info("MAIN", "Hardware watchdog started ({}ms)".format(config.WATCHDOG_TIMEOUT_MS))
        else:
            log_warn("MAIN", "Hardware watchdog unavailable, running without watchdog")

    # ===== 摄像头初始化 =====
    try:
        cam = Camera(config.CAM_WIDTH, config.CAM_HEIGHT, config.CAM_FORMAT)
        log_info("CAM", "Camera initialized ({}x{})".format(config.CAM_WIDTH, config.CAM_HEIGHT))
    except Exception as e:
        fatal_reboot("CAM", "Camera init failed", e)
        return

    # ===== 人员检测器初始化（YOLOv5n）=====
    try:
        detector = PersonDetector(
            config.DET_MODEL_PATH,
            config.CONF_THRESHOLD,
            config.NMS_THRESHOLD,
        )
        log_info("DET", "Detector initialized: {}".format(config.DET_MODEL_PATH))
    except Exception as e:
        fatal_reboot("DET", "Detector init failed", e)
        return

    # ===== 头部姿态分析器初始化 =====
    try:
        pose_analyzer = HeadPoseAnalyzer(
            config.POSE_MODEL_PATH if not config.POSE_GEOMETRIC else None,
            use_geometric=config.POSE_GEOMETRIC,
        )
        log_info("POSE", "Pose analyzer initialized (geometric={})".format(config.POSE_GEOMETRIC))
    except Exception as e:
        fatal_reboot("POSE", "Pose analyzer init failed", e)
        return

    # ===== 跟踪器、状态机、语音报警初始化 =====
    tracker = Tracker(config.IOU_THRESHOLD, config.MAX_MISSED)
    fsm = BehaviorStateMachine()
    voice = VoiceAlert(config.ALERT_WAV, config.BEEP_PIN)
    log_info("MAIN", "Tracker/FSM/Voice initialized")

    # ===== 可选 LCD 显示（调试用）=====
    lcd_display = init_display()
    if lcd_display:
        log_info("MAIN", "LCD display enabled")

    log_info("MAIN", "Main loop started")
    log_info("CONF", "head_down_threshold={} cooldown={} skip={} geo={}".format(
        config.HEAD_DOWN_THRESHOLD, config.COOLDOWN_FRAMES,
        config.IDLE_FRAME_SKIP, config.POSE_GEOMETRIC))

    frame_count = 0
    loop_time = time.ticks_ms()
    mem_check_count = 0
    target_fps = 30  # target frame rate
    target_frame_ms = 1000 // target_fps

    try:
        while True:
            frame_count += 1
            mem_check_count += 1

            # ===== 喂狗 =====
            _watchdog.feed_if_needed(config.WATCHDOG_FEED_INTERVAL)

            # ===== 捕获一帧 =====
            try:
                img = cam.capture()
            except Exception as e:
                log_warn("CAM", "Capture failed: {}".format(e))
                time.sleep_ms(50)
                continue

            # ===== 空闲时跳帧以降低功耗 =====
            if fsm.state == fsm.IDLE and frame_count % config.IDLE_FRAME_SKIP != 0:
                del img
                continue

            # ===== 检测画面中的人员 =====
            persons = None
            try:
                persons = detector.detect(img)
            except Exception as e:
                log_error("DET", "Detection failed: {}".format(e))

            if persons:
                # 更新多目标跟踪
                tracks = tracker.update(persons)

                # 对每个被跟踪对象进行头部姿态分析
                for tid, t in tracks.items():
                    if t["missed"] > 0:
                        continue
                    try:
                        is_looking_down = pose_analyzer.analyze(img, t["bbox"])
                        t["head_down"] = is_looking_down
                    except Exception as e:
                        log_error("POSE", "Pose analyze failed for {}: {}".format(tid, e))
                        t["head_down"] = False

                # 通过状态机判断是否触发报警
                alerts = fsm.update(tracks, config.HEAD_DOWN_THRESHOLD, config.COOLDOWN_FRAMES)

                # 处理报警
                for tid in alerts:
                    log_info("ALERT", "Person#{} looking down at phone!".format(tid))
                    voice.announce()

                # 释放跟踪器和报警列表
                del tracks, alerts

            # ===== 调试叠加层：绘制边界框和状态信息 =====
            if config.DEBUG and persons:
                for tid, t in tracker.tracks.items():
                    try:
                        x, y, w, h = t["bbox"]
                        color = (255, 0, 0) if t.get("head_down", False) else (0, 255, 0)
                        img.draw_rectangle(x, y, w, h, color=color, thickness=2)
                        label = "P{}".format(tid)
                        if t.get("head_down", False):
                            label += " DOWN"
                        label += " {}".format(t.get("head_down_count", 0))
                        img.draw_string(x, y - 12, label, color=color)
                        img.draw_string(x, y + h + 2, "{:.2f}".format(t.get("score", 0)), color=color)
                    except Exception:
                        pass

            # ===== LCD 显示 =====
            if lcd_display:
                try:
                    from media.display import Display
                    Display.show(img)
                except Exception:
                    pass

            # ===== 释放中间变量，防止内存泄漏 =====
            del img
            if persons is not None:
                del persons

            # ===== 内存监控 =====
            if mem_check_count >= config.MEMORY_CHECK_INTERVAL:
                mem_check_count = 0
                _check_memory()
                gc.collect()

            # ===== 帧率统计（每 100 帧输出一次）=====
            if frame_count % 100 == 0:
                elapsed = time.ticks_diff(time.ticks_ms(), loop_time)
                fps = 100000 / elapsed if elapsed > 0 else 0
                mem = gc.mem_alloc() + gc.mem_free()
                mem_used = gc.mem_alloc()
                log_info("PERF", "frame={} fps={:.1f} tracks={} state={} mem={}KB".format(
                    frame_count, fps, len(tracker.tracks), fsm.state, mem_used // 1024))
                loop_time = time.ticks_ms()
                gc.collect()

            # ===== Let out CPU, dynamic sleep to maintain target FPS =====
            elapsed = time.ticks_diff(time.ticks_ms(), loop_time)
            sleep_ms = max(1, target_frame_ms - (elapsed % target_frame_ms))
            time.sleep_ms(sleep_ms)

    except KeyboardInterrupt:
        log_info("MAIN", "User interrupted")
    except MemoryError as e:
        fatal_reboot("MAIN", "Out of memory!", e)
    except Exception as e:
        log_error("MAIN", "Unexpected error in main loop: {}".format(e))
        try:
            sys.print_exception(e)
        except Exception:
            pass
        # 致命异常：记录后重启
        log_fatal("MAIN", "Fatal error, rebooting", e)
        _watchdog.force_reboot(2000)
    finally:
        # ===== 释放所有资源 =====
        log_info("MAIN", "Shutting down...")
        try:
            cam.deinit()
        except Exception:
            pass
        try:
            detector.deinit()
        except Exception:
            pass
        try:
            pose_analyzer.deinit()
        except Exception:
            pass
        tracker.cleanup()
        try:
            from media.media import MediaManager
            MediaManager.deinit()
        except Exception:
            pass
        log_info("MAIN", "Shutdown complete")
        log_shutdown()
        gc.collect()


if __name__ == "__main__":
    _load_boot_count()
    log_init(enabled=config.LOG_ENABLED, retention_days=config.LOG_RETENTION_DAYS)
    main()
    log_shutdown()
