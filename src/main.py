#
# Behaviour Detection System - Main Entry
# CANMV K230 / MicroPython
#
import time
import gc

import config
from camera import Camera
from detector import PersonDetector
from tracker import Tracker
from pose import HeadPoseAnalyzer
from behavior import BehaviorStateMachine
from voice import VoiceAlert

def main():
    print("[BOOT] Initialising...")

    # Camera
    cam = Camera(config.CAM_WIDTH, config.CAM_HEIGHT, config.CAM_FORMAT)
    print("[OK] Camera")

    # Detector
    detector = PersonDetector(
        config.DET_MODEL_PATH,
        config.CONF_THRESHOLD,
        config.NMS_THRESHOLD,
    )
    print("[OK] Detector")

    # Pose
    pose_analyzer = HeadPoseAnalyzer(
        config.POSE_MODEL_PATH if not config.POSE_GEOMETRIC else None,
        use_geometric=config.POSE_GEOMETRIC,
    )
    print("[OK] Pose")

    # Tracker + State + Voice
    tracker = Tracker(config.IOU_THRESHOLD, config.MAX_MISSED)
    fsm = BehaviorStateMachine()
    voice = VoiceAlert(config.ALERT_WAV, config.BEEP_PIN)

    # Optional LCD display for debug
    try:
        import lcd
        lcd.init()
        lcd_display = True
    except ImportError:
        lcd_display = False

    print("[BOOT] Starting main loop")
    print(f"[CONF] head_down_threshold={config.HEAD_DOWN_THRESHOLD}")
    print(f"[CONF] cooldown_frames={config.COOLDOWN_FRAMES}")
    print(f"[CONF] frame={config.CAM_WIDTH}x{config.CAM_HEIGHT}")
    print(f"[CONF] pose_geometric={config.POSE_GEOMETRIC}")

    frame_count = 0
    loop_time = time.ticks_ms()

    try:
        while True:
            frame_count += 1

            # Capture
            img = cam.capture()

            # Skip frames when idle to save power
            if fsm.state == fsm.IDLE and frame_count % config.IDLE_FRAME_SKIP != 0:
                continue

            # Detect persons
            persons = detector.detect(img)
            if persons:
                # Update tracker
                tracks = tracker.update(persons)

                # Head pose analysis for each tracked person
                for tid, t in tracks.items():
                    if t["missed"] > 0:
                        continue
                    is_looking_down = pose_analyzer.analyze(img, t["bbox"])
                    t["head_down"] = is_looking_down

                # Behavior state machine
                alerts = fsm.update(tracks, config.HEAD_DOWN_THRESHOLD, config.COOLDOWN_FRAMES)

                # Handle alerts
                for tid in alerts:
                    print(f"[ALERT] Person#{tid} looking down at phone!")
                    voice.announce()

            # Debug overlay
            if config.DEBUG and persons:
                for tid, t in tracker.tracks.items():
                    x, y, w, h = t["bbox"]
                    # Draw bbox
                    color = (255, 0, 0) if t.get("head_down", False) else (0, 255, 0)
                    img.draw_rectangle(x, y, w, h, color=color, thickness=2)
                    # Draw ID and state
                    label = f"P{tid}"
                    if t.get("head_down", False):
                        label += " DOWN"
                    label += f" {t.get('head_down_count', 0)}"
                    img.draw_string(x, y - 12, label, color=color)
                    img.draw_string(x, y + h + 2, f"{t.get('score', 0):.2f}", color=color)

            # Display
            if lcd_display:
                lcd.display(img)

            # Frame rate tracking
            if frame_count % 100 == 0:
                elapsed = time.ticks_diff(time.ticks_ms(), loop_time)
                fps = 100000 / elapsed if elapsed > 0 else 0
                print(f"[PERF] frame={frame_count} fps={fps:.1f} tracks={len(tracker.tracks)} state={fsm.state}")
                loop_time = time.ticks_ms()
                gc.collect()

            # Yield to background tasks
            time.sleep_ms(5)

    except KeyboardInterrupt:
        print("[SHUTDOWN] User interrupted")
    except Exception as e:
        print(f"[ERROR] {e}")
        import sys
        sys.print_exception(e)
    finally:
        cam.deinit()
        detector.deinit()
        pose_analyzer.deinit()
        tracker.cleanup()
        print("[SHUTDOWN] Done")

if __name__ == "__main__":
    main()
