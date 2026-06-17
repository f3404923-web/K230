# CANMV MicroPython API 参考

## 摄像头 (sensor)

初始化:
from media.sensor import Sensor
sensor = Sensor()
sensor.reset()
sensor.set_framesize(width=640, height=480)
sensor.run()

常用方法:
sensor.reset()           复位摄像头
sensor.set_framesize(w,h) 设置分辨率
sensor.snapshot()        捕获一帧

## LCD 显示 (display)

from media.display import Display, DisplayType
Display.init(DisplayType.LCD)
Display.show(img)

## AI 推理

from media.pipe import Pipe
model = Pipe('/sd/model.kmodel')
model.load()
output = model.forward(img)

## 高层 AI 应用

from app_ai import AppFaceDetect
ai = AppFaceDetect()
ai.init_model()
result = ai.run(img)
for r in result:
    img.draw_rectangle(r.x(), r.y(), r.w(), r.h())

## GPIO

from machine import Pin
pin = Pin(Pin.GPIO1, Pin.OUT)
pin.value(1)

## UART

from machine import UART
uart = UART(UART.UART0, 115200)
uart.write('hello')
data = uart.read(1024)

## 图像处理

img = sensor.snapshot()
img.copy()
img.resize(w, h)
img.draw_rectangle(x, y, w, h, color, thickness)
img.draw_circle(x, y, r, color)
img.draw_string(x, y, text, color)
