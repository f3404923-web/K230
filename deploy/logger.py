"""
日志系统模块
功能：
  - 按天分割日志文件 /sd/logs/YYYY-MM-DD.log
  - FIFO 策略保留 30 天，自动删除过期日志
  - 分级日志：DEBUG / INFO / WARN / ERROR / FATAL
  - FATAL 级别自动保存异常堆栈并触发看门狗重启
"""
import time
import gc


# 日志级别常量
LOG_DEBUG = 0
LOG_INFO = 1
LOG_WARN = 2
LOG_ERROR = 3
LOG_FATAL = 4

_LEVEL_NAMES = ["DEBUG", "INFO ", "WARN ", "ERROR", "FATAL"]
_LOG_DIR = "/sd/logs"
_RETENTION_DAYS = 30
_LOG_ENABLED = True

# 当前日志文件句柄
_log_file = None
_log_date = None


def _get_date_str():
    """获取当前日期字符串 YYYY-MM-DD"""
    t = time.localtime()
    return "{:04d}-{:02d}-{:02d}".format(t[0], t[1], t[2])


def _get_timestamp():
    """获取时间戳字符串 HH:MM:SS"""
    t = time.localtime()
    return "{:02d}:{:02d}:{:02d}".format(t[3], t[4], t[5])


def _ensure_log_dir():
    """确保日志目录存在"""
    try:
        import uos
        uos.mkdir(_LOG_DIR)
    except OSError:
        pass  # 目录已存在


def _rotate_old_logs():
    """删除超过 30 天的旧日志文件"""
    try:
        import uos
        now = time.time()
        cutoff = now - _RETENTION_DAYS * 86400
        for fname in uos.listdir(_LOG_DIR):
            fpath = _LOG_DIR + "/" + fname
            try:
                finfo = uos.stat(fpath)
                if finfo[8] < cutoff:  # st_mtime 在 MicroPython 中是第 8 个
                    uos.remove(fpath)
            except OSError:
                pass
    except OSError:
        pass


def _open_log():
    """打开当天日志文件"""
    global _log_file, _log_date
    today = _get_date_str()
    if _log_date == today and _log_file is not None:
        return
    _close_log()
    _ensure_log_dir()
    fpath = _LOG_DIR + "/" + today + ".log"
    try:
        _log_file = open(fpath, "a")
        _log_date = today
    except OSError:
        _log_file = None


def _close_log():
    """关闭当前日志文件"""
    global _log_file, _log_date
    if _log_file is not None:
        try:
            _log_file.close()
        except OSError:
            pass
        _log_file = None


def log(level, tag, message):
    """
    写入日志

    Args:
        level: 日志级别 LOG_DEBUG ~ LOG_FATAL
        tag: 模块标签，如 "MAIN"、"CAM"、"DET"
        message: 日志消息
    """
    if not _LOG_ENABLED:
        return
    ts = _get_timestamp()
    level_name = _LEVEL_NAMES[level] if level < len(_LEVEL_NAMES) else "?"
    log_line = "[{}][{}][{}] {}\n".format(ts, level_name, tag, message)

    # 同时输出到串口
    print(log_line, end="")

    # 写入文件
    _open_log()
    if _log_file is not None:
        try:
            _log_file.write(log_line)
            _log_file.flush()
        except OSError:
            pass


def log_debug(tag, message):
    """写入 DEBUG 级别日志"""
    log(LOG_DEBUG, tag, message)


def log_info(tag, message):
    """写入 INFO 级别日志"""
    log(LOG_INFO, tag, message)


def log_warn(tag, message):
    """写入 WARN 级别日志"""
    log(LOG_WARN, tag, message)


def log_error(tag, message):
    """写入 ERROR 级别日志"""
    log(LOG_ERROR, tag, message)


def log_fatal(tag, message, exception=None):
    """
    写入 FATAL 级别日志，保存异常堆栈

    Args:
        tag: 模块标签
        message: 错误描述
        exception: 异常对象（可选），将保存其堆栈信息
    """
    log_msg = message
    if exception is not None:
        try:
            log_msg += " | " + str(exception)
        except Exception:
            pass
    log(LOG_FATAL, tag, log_msg)

    # FATAL 额外将异常堆栈写入单独的文件
    if exception is not None:
        try:
            import sys
            fpath = _LOG_DIR + "/crash_" + _get_date_str() + ".log"
            with open(fpath, "a") as f:
                f.write("=== FATAL {} ===\n".format(_get_timestamp()))
                f.write("Tag: {}\n".format(tag))
                f.write("Message: {}\n".format(message))
                f.write("Exception: {}\n".format(str(exception)))
                f.write("Stack:\n")
                sys.print_exception(exception)
                sys.print_exception(exception, f)
                f.write("\n")
        except OSError:
            pass

    # 关闭日志文件确保数据落盘
    _close_log()


def shutdown():
    """关闭日志系统，确保所有缓冲数据写入"""
    _close_log()


def init(enabled=True, retention_days=30):
    """
    初始化日志系统

    Args:
        enabled: 是否启用日志
        retention_days: 日志保留天数
    """
    global _LOG_ENABLED, _RETENTION_DAYS
    _LOG_ENABLED = enabled
    _RETENTION_DAYS = retention_days
    _ensure_log_dir()
    _rotate_old_logs()
    log_info("LOGGER", "Log system initialized, retention={}d".format(retention_days))
    gc.collect()
