import sensor
import image
import time

class Camera:
    def __init__(self, width=640, height=480, fmt="RGB565"):
        self.width = width
        self.height = height
        self.fmt = fmt

        sensor.reset()
        if fmt == "RGB565":
            sensor.set_pixformat(sensor.RGB565)
        else:
            sensor.set_pixformat(sensor.GRAYSCALE)

        # Map resolution
        SIZE_MAP = {
            (160, 120): sensor.QQQVGA,
            (320, 240): sensor.QVGA,
            (640, 480): sensor.VGA,
            (800, 600): sensor.SVGA,
        }
        target = SIZE_MAP.get((width, height), sensor.QVGA)
        sensor.set_framesize(target)
        sensor.set_windowing((width, height))

        sensor.run(1)
        time.sleep_ms(200)
        # skip auto-exposure settle frames
        sensor.skip_frames(30)

    def capture(self):
        return sensor.snapshot()

    def deinit(self):
        sensor.run(0)
