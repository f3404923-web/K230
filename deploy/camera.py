from media.sensor import Sensor
from media.media import MediaManager
import time


class Camera:
    """摄像头模块，封装 CANMV K230 的 Sensor API"""

    def __init__(self, width=640, height=480, fmt="RGB565"):
        """
        初始化摄像头传感器

        Args:
            width: 图像宽度（像素）
            height: 图像高度（像素）
            fmt: 像素格式（RGB565 或 GRAYSCALE）
        """
        self.width = width
        self.height = height
        self.fmt = fmt
        self.sensor = None

        # 初始化传感器
        self.sensor = Sensor()
        self.sensor.reset()

        # 设置像素格式
        if fmt == "RGB565":
            self.sensor.set_pixformat(self.sensor.RGB565)
        else:
            self.sensor.set_pixformat(self.sensor.GRAYSCALE)

        # 设置分辨率（K230 使用宽高参数，不使用枚举值）
        self.sensor.set_framesize(width=width, height=height)

        # 启动传感器
        self.sensor.run()

        # 等待传感器稳定
        time.sleep_ms(200)

        # 跳过自动曝光稳定帧
        self.sensor.skip_frames(30, timeout=3000)

    def capture(self):
        """捕获一帧图像"""
        return self.sensor.snapshot()

    def deinit(self):
        """释放摄像头资源"""
        if self.sensor:
            self.sensor.stop()
            self.sensor = None
