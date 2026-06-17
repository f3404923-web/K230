---
name: canmv-k230-dev
description: CANMV K230 嵌入式 AI 视觉平台开发支持。包括 K230 SDK 编译、CANMV 固件烧录、MicroPython 脚本开发、AI 模型部署（NNCase 工具链）、串口调试等全流程。用于 K230 开发板的嵌入式 AI 视觉应用开发场景。
---

# K230 CanMV Development Skill

This skill helps Codex generate code for K230 / CanMV MicroPython development.

## When to use
Use when user asks about:
- CanMV camera programming
- K230 AI vision pipeline
- sensor / lcd / media API
- image processing or AI inference on K230

## Core API patterns

### Camera init
```python
from media.sensor import Sensor
sensor = Sensor()
sensor.reset()
sensor.set_framesize(width=640, height=480)
sensor.run()
```

### Display init
```python
from media.display import Display, DisplayType
Display.init(DisplayType.LCD)
```

### Media pipeline
```python
from media.media import MediaManager
MediaManager.init()
# ... sensor + display setup ...
MediaManager.deinit()
```

### Capture and display loop
```python
while True:
    img = sensor.snapshot()
    Display.show(img)
```

### AI inference with KPU
```python
from media.pipe import Pipe
from app_ai import AppFaceDetect  # or AppPersonDetect etc.

ai = AppFaceDetect()
ai.init_model()
result = ai.run(img)
for r in result:
    img.draw_rectangle(r.x(), r.y(), r.w(), r.h())
```

### Low-level KPU
```python
from media.pipe import Pipe
model = Pipe('/sd/model.kmodel')
model.load()
output = model.forward(img)
```

### Image drawing
```python
img.draw_rectangle(x, y, w, h, color, thickness)
img.draw_string(x, y, text, color)
img.draw_circle(x, y, r, color)
img.draw_line(x1, y1, x2, y2, color)
img.copy()
img.resize(w, h)
```

### GPIO
```python
from machine import Pin
pin = Pin(Pin.GPIO1, Pin.OUT)
pin.value(1)
```

### UART
```python
from machine import UART
uart = UART(UART.UART0, 115200)
uart.write('hello')
data = uart.read(1024)
```

## Resources
- [microPython-api.md](references/micropython-api.md) - sensor/display/media/KPU full API
- [nncase-guide.md](references/nncase-guide.md) - model conversion (TF/ONNX to KMODEL)
- [sdk-reference.md](references/sdk-reference.md) - SDK build, toolchain, board info