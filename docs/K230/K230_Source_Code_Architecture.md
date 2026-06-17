# K230 程序源码架构说明

## 源码整体架构

```
程序源码/
├── 01.start/         - 启动引导 (检查按键是否按下,决定是否启动主程序)
├── 02.Basic/         - 基础例程 (24个Python示例)
├── 03.Drawing/       - 画图功能 (8个)
├── 04.Detecting/     - 图形检测 (6个)
├── 05.Color/         - 颜色识别 (4个)
├── 06.Codes/         - 码类识别 (4个)
├── 06.cv_lite/       - CV_lite图像处理加速 (28个)
├── 07.Face/          - 人脸识别 (7个)
├── 08.Body/          - 人体特征 (10个)
├── 09.Scene/         - 场景应用 (12个)
├── 10.Media/         - 音视频处理 (9个)
├── 11.Network/       - 网络基础 (16个)
├── 12.Lvgl/          - LVGL图形界面 (6个)
├── 13.training/      - 模型训练 (19个,含yolo训练脚本)
├── 14.export/        - 导出案例 (87个,多主控通讯)
│   ├── CanmvIDE-K230/   - K230端主程序 (17个AI应用)
│   ├── STM32-K230/      - STM32端C代码 (17个协议解析)
│   ├── Jetson-K230/     - Jetson端Python转发代码
│   ├── PICO-K230/       - Pico端Python转发代码
│   ├── Raspberrypi-K230/- RPi端Python转发代码
│   ├── RDK-K230/        - RDK端Python转发代码
│   ├── arduino-K230/    - Arduino端代码
│   ├── ESP32-K230/      - ESP32端代码
│   ├── microbit-K230/   - Micro:bit端代码
│   ├── MSPM0-K230/      - MSPM0端代码
│   ├── MSPM0/           - MSPM0 FWLib标准库
│   └── MSPM0_Car/       - MSPM0底盘控制代码
├── 15.expand/        - 拓展案例 (28个)
│   ├── MSPM0轮式底盘/     - MSPM0底盘K230源码 (14个)
│   └── STM32轮式底盘/     - STM32底盘K230源码 (14个,与MSPM0相同)
├── 15.touch/         - 触摸玩法 (2个)
└── 16.AI/            - AI大模型 (9个,含阿里云/百度云API调用)
```

## 核心库依赖

所有K230端Python程序依赖以下自定义库:

| 库 | 路径 | 功能 |
|----|------|------|
| `libs.PipeLine` | K230固件内置 | Pipeline框架,摄像头→AI→显示流水线 |
| `libs.AIBase` | K230固件内置 | AI应用基类,封装kmodel加载/推理 |
| `libs.AI2D` | K230固件内置 | 图像2D预处理(缩放/裁剪/归一化) |
| `libs.YbProtocol` | 亚博自定义 | 串口通信协议封装 |
| `ybUtils.YbUart` | 亚博自定义 | UART串口通信封装 |
| `ybUtils.YbRGB` | 亚博自定义 | RGB LED控制 |
| `ybUtils.YbBuzzer` | 亚博自定义 | 蜂鸣器控制 |
| `ybUtils.YbKey` | 亚博自定义 | 按键检测 |
| `nncase_runtime` | K230固件内置 | KPU神经网络推理运行时 |
| `aidemo` | K230固件内置 | AI演示加速库(C实现) |
| `aicube` | K230固件内置 | AI Cube后处理库 |
| `media.sensor` | K230固件内置 | 摄像头传感器接口 |
| `media.display` | K230固件内置 | 显示输出接口(LCD/HDMI) |
| `media.media` | K230固件内置 | 媒体管理器 |

## 基础例程清单 (02.Basic)

| 编号 | 文件 | 功能 |
|:----:|------|------|
| 01 | fpioa.py | FPIOA引脚配置/查询 |
| 02.1 | rgb.py | RGB灯控制 |
| 02.2 | better_rgb.py | 呼吸灯效果 |
| 03.1 | buzzer.py | 蜂鸣器基础 |
| 03.2 | twinkle_twinkle.py | 蜂鸣器播放音乐 |
| 04 | key.py | 按键检测 |
| 05 | uart.py | 串口通信(IO9/IO10) |
| 06 | i2c_oled.py | I2C驱动SSD1306 OLED |
| 07 | pwm.py | PWM输出 |
| 08 | wdt.py | 看门狗定时器 |
| 09 | timer.py | Timer计时器 |
| 10 | fft.py | FFT频谱分析 |
| 11 | sha256.py | SHA256加密 |
| 12 | aes.py | AES加密 |
| 13 | thread.py | 多线程 |
| 14 | file.py | 文件读写 |
| 15 | Image.py | 图像显示基础 |
| 16 | touch.py | 触摸屏交互 |
| 17 | sensor.py | 摄像头显示 |
| 18.1 | sensor_hmirror.py | 摄像头水平镜像 |
| 18.2 | sensor_vflip.py | 摄像头垂直翻转 |
| 19 | snapshot.py | 拍照保存 |

## 多主控通讯核心应用 (CanmvIDE-K230)

这17个是K230端的主程序,通过UART将识别结果发送给外部MCU:

| 编号 | 文件 | 功能 | 输出协议 |
|:----:|------|------|----------|
| 01 | color_detect.py | 颜色识别 | $len,01,x,y,w,h# |
| 02 | find_barcodes.py | 条形码识别 | $len,02,x,y,w,h,msg# |
| 03 | find_qrcodes.py | 二维码识别 | $len,03,x,y,w,h,msg# |
| 04 | find_apriltag.py | AprilTag码识别 | $len,04,x,y,w,h,id,deg# |
| 05 | find_datamatrices.py | DM码识别 | $len,05,x,y,w,h,msg,deg# |
| 06 | face_detection.py | 人脸检测 | $len,06,x,y,w,h# |
| 07 | eye_gaze.py | 注视方向 | $len,07,sx,sy,ex,ey# |
| 08 | face_recognition.py | 人脸识别 | $len,08,x,y,w,h,name,score# |
| 09 | person_detection.py | 人体检测 | $len,09,x,y,w,h# |
| 10 | falldown_detect.py | 跌倒检测 | $len,10,x,y,w,h,msg,score# |
| 11 | hand_detection.py | 手掌检测 | $len,11,x,y,w,h# |
| 12 | gesture.py | 手势识别 | $len,12,msg# |
| 13 | ocr_rec.py | OCR字符识别 | $len,13,msg# |
| 14 | object_detect_yolov8n.py | 物体检测(YOLOv8n) | $len,14,x,y,w,h,class,score# |
| 15 | nano_tracker.py | 目标跟踪 | $len,15,x,y,w,h# |
| 16 | self_learning.py | 自学习物体识别 | $len,16,x,y,w,h,name,score# |
| 17 | licence_rec.py | 车牌识别 | $len,17,plate# |

## AI应用通用代码结构

```python
# 1. 导入依赖
from libs.PipeLine import PipeLine, ScopedTiming
from libs.AIBase import AIBase
from libs.AI2D import Ai2d
import nncase_runtime as nn
import aidemo
from libs.YbProtocol import YbProtocol
from ybUtils.YbUart import YbUart

# 2. 定义AI应用类(继承AIBase)
class MyApp(AIBase):
    def __init__(self, kmodel_path, ...):
        super().__init__()  # 初始化AI基类
        self.ai2d = Ai2d()  # 图像预处理
        # 配置kmodel输入输出
        
    def preprocess(self, image):  # 预处理
        return image
    
    def postprocess(self, results):  # 后处理
        return boxes

# 3. 主循环
sensor = Sensor()
sensor.reset()
sensor.run()

display = Display()

while True:
    img = sensor.snapshot()        # 采集图像
    results = my_app.run(img)      # AI推理
    my_app.draw_result(img, results)  # 绘制结果
    display.show(img)              # 显示
    pto.send_data(results)         # 串口发送
`
