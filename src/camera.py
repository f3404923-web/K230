# Camera module
import sensor
import image

class Camera:
    def __init__(self, width=640, height=480):
        sensor.reset()
        sensor.set_pixformat(sensor.RGB565)
        sensor.set_framesize(self._find_size(width, height))
        sensor.set_windowing((width, height))
        sensor.run(1)
        self.width = width
        self.height = height

    def _find_size(self, w, h):
        sizes = {
            (320, 240): sensor.QQVGA,
            (160, 120): sensor.QQQVGA,
            (640, 480): sensor.VGA,
            (800, 600): sensor.SVGA,
        }
        return sizes.get((w, h), sensor.QVGA)

    def capture(self):
        return sensor.snapshot()

    def deinit(self):
        sensor.run(0)
