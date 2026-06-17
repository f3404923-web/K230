"""
看门狗模块
功能：
  - K230 硬件看门狗初始化与喂狗
  - 可配置超时时间
  - 支持强制重启（用于致命错误后自动恢复）
"""
import time
import gc


class Watchdog:
    """K230 硬件看门狗封装"""

    def __init__(self, timeout_ms=20000):
        """
        初始化看门狗

        Args:
            timeout_ms: 看门狗超时时间（毫秒），超过此时间未喂狗则系统重启
        """
        self._wdt = None
        self._enabled = False
        self._timeout_ms = timeout_ms
        self._last_feed = 0
        self._feed_count = 0

    def start(self):
        """启动看门狗"""
        try:
            from machine import WDT
            self._wdt = WDT(0, self._timeout_ms)
            self._enabled = True
            self._last_feed = time.ticks_ms()
            return True
        except ImportError:
            # 开发环境无硬件看门狗，降级为软件计时
            self._enabled = False
            return False
        except Exception:
            self._enabled = False
            return False

    def feed(self):
        """
        喂狗，应在主循环中定期调用

        Returns:
            True 表示喂狗成功，False 表示看门狗未启动
        """
        if not self._enabled or self._wdt is None:
            return False
        try:
            self._wdt.feed()
            self._feed_count += 1
            self._last_feed = time.ticks_ms()
            return True
        except Exception:
            return False

    def feed_if_needed(self, max_interval_ms=5000):
        """
        按需喂狗：如果距离上次喂狗超过指定时间则喂狗

        Args:
            max_interval_ms: 最大喂狗间隔（毫秒）

        Returns:
            True 表示执行了喂狗
        """
        if not self._enabled:
            return False
        now = time.ticks_ms()
        if time.ticks_diff(now, self._last_feed) > max_interval_ms:
            return self.feed()
        return False

    def force_reboot(self, delay_ms=500):
        """
        强制重启系统（用于致命错误恢复）

        Args:
            delay_ms: 重启前等待时间（毫秒），用于日志落盘
        """
        import machine
        if delay_ms > 0:
            time.sleep_ms(delay_ms)
        machine.reset()

    def stop(self):
        """停止看门狗（通常不需要手动调用）"""
        self._enabled = False
        self._wdt = None
        gc.collect()

    @property
    def is_enabled(self):
        """看门狗是否已启用"""
        return self._enabled

    @property
    def feed_count(self):
        """喂狗总次数"""
        return self._feed_count

    @property
    def ms_since_last_feed(self):
        """距离上次喂狗的毫秒数"""
        return time.ticks_diff(time.ticks_ms(), self._last_feed)
