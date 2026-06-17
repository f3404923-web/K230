# K230 视觉模块 完整技术参考文档

> 生成日期: 2026-06-16
> 数据来源: K230_v1.0原理图.pdf + 各API手册/例程PDF

---

## 目录

1. [硬件架构](#1-硬件架构)
2. [开发环境搭建](#2-开发环境搭建)
3. [引脚与FPIOA分配](#3-引脚与fpioa分配)
4. [基础外设API](#4-基础外设api)
5. [图像处理API](#5-图像处理api)
6. [AI Pipeline 开发](#6-ai-pipeline-开发)
7. [代码目录结构](#7-代码目录结构)
8. [常见问题](#8-常见问题)

---

## 1. 硬件架构

### 1.1 核心硬件

| 项目 | 规格 |
|------|------|
| SoC | K230 (宜鼎智能, RISC-V+C906) |
| NPU | 0.68 TOPS INT8 |
| Flash | W25Q256FV 32MB SPI NOR (Quad) |
| SDRAM | GP2C16E12L12FB x2 = 256MB DDR3L |
| WiFi/BT | AP6256 (AP6212 + BTB8317) |
| 以太网 | W5500F512 SPI + LAN8720A PHY |
| 音频输入 | DEV1920TXM I2S MIC (FPC) |
| 音频输出 | SGM4680 2.2W 耳放 + 3.5mm |
| 摄像头 | x2 MIPI CSI (FPC20P) |
| 显示 | LCD 80x160 SPI + HDMI |
| SD 卡 | MicroSD (SDIO) |
| 触控 | CST816DSE (I2C) |

### 1.2 电源架构

| 电压轨 | 来源 | 用途 |
|--------|------|------|
| VDD_5V | USB-C (TYPE-C16P) | 板级供电输入 |
| VDD_0V8 | U1 (TLV62569DBVR) | K230 核心电压 |
| VDD_1V1 | U2 (TLV62569DBVR) | K230 辅助核心 |
| VDD_1V8 | U4 (TLV62569DBVR) | 外设数字逻辑 |
| VDD_3V3 | U3 (TLV62569DBVR) | I/O / 传感器 / 通信 |

### 1.3 连接器一览

| 连接器 | 类型 | 功能 |
|--------|------|------|
| J2 | USB-C 16P | 供电 + USB 2.0 |
| MIC1 | FPC20P | I2S 麦克风 |
| CAM1/CAM2 | FPC20P | MIPI CSI 摄像头 |
| HDMI | Type-A | HDMI 输出 |
| SD | MicroSD | SDIO 存储卡 |
| J4 | PH2.0-4P | 外部 3.3V UART |
| COM1-COM8 | M2.0-2P | 扩展 GPIO |
| J5/J6 | 2x6 Header | GPIO 扩展 |
| BT_A/WIFI_A | IPEX1.0 | 天线接口 |

### 1.4 保险丝

| 编号 | 额定电流 | 位置 |
|------|----------|------|
| F1 | 1.2A | VDD_5V |
| F2 | 300mA | VDD_3V3 |
| F3 | 300/400mA | VDD_3V3 |

---

## 2. 开发环境搭建

### 2.1 固件烧录 (首次使用)

准备: TF卡 (>4GB, FAT32), USB-C 数据线
固件: CanMV_K230_YAHBOOM_micropython_img
工具: K230BurningTool-Windows.zip, zadig-2.9.exe

步骤:
1. 下载固件并解压出 .img 文件
2. 取出 K230 上的 TF 卡（不要插卡烧录）
3. 连接 USB-C 到电脑 USB3.0 接口
4. 驱动安装: 打开 zadig-2.9.exe -> 选择 K230 USB Boot Device -> Install Driver
5. 打开 K230BurningTool.exe -> 选择固件 -> 目标介质选 SD Card
6. 插入 TF 卡 -> 点击"开始"
7. 烧录完成后将 TF 卡插回 K230，按 RESET 重启

### 2.2 canMV IDE 使用

下载 canmv-ide-for-k230_v4.0.7.exe 安装。
USB-C 连接电脑，IDE 自动识别串口
点击"连接" -> 打开 .py 文件 -> 点击"运行"

### 2.3 离线运行

将 main.py 放到 TF 卡根目录，上电自动执行。

---

## 3. 引脚与FPIOA分配

### 3.1 FPIOA 概念

K230 引脚支持 FPIOA (Field Programmable Input and Output Array)：
- 物理 PAD 可复用多种功能 (UART/IIC/PWM 等)
- 一个 PAD 同一时间只能使用一种功能
- 通过 machine.FPIOA 类配置

`python
from machine import FPIOA
fpioa = FPIOA()
fpioa.help()             # 打印所有引脚配置
fpioa.set_function(42, FPIOA.GPIO42)  # 设置功能
`

### 3.2 引出引脚

12-Pin GPIO 排针 (散热片旁):

| Pin | 信号 | 可复用功能 |
|-----|------|-----------|
| 1 | GPIO42 | UART1_RTS / PWM0 / QSPI1_D2 |
| 2 | GPIO43 | UART1_CTS / PWM1 / QSPI1_D3 |
| 3 | GPIO33 | IIC0_SDA / IIS_WS / UART3_RXD |
| 4 | GND | - |
| 5 | GPIO32 | IIC0_SCL / IIS_CLK / UART3_TXD |
| 6 | GPIO26 | MMC1_CLK / PDM_CLK |
| 7 | GND | - |
| 8 | GPIO34 | IIC1_SCL / IIS_D_IN0 / PDM_IN3 / UART3_RTS |
| 9 | 5V输出 | - |
| 10 | GPIO35 | IIC1_SDA / IIS_D_OUT0 / PDM_IN1 / UART3_CTS |
| 11 | 5V输出 | - |
| 12 | 3.3V输出 | - |

USB口旁 4-Pin 通信接口:

| Pin | 信号 | 可复用功能 |
|-----|------|-----------|
| 1 | 5V | - |
| 2 | GND | - |
| 3 | UART1_TXD | GPIO9 / PWM4 / IIC1_SCL |
| 4 | UART1_RXD | GPIO10 / PWM5 / IIC1_SDA |

### 3.3 扩展 IO COM1-COM8

| 端口 | GPIO | 说明 |
|------|------|------|
| COM1 | GPIO32 | 通过 R71=220R |
| COM2 | GPIO33 | 通过 R72=220R |
| COM3 | GPIO34 | 通过 R74=220R |
| COM4 | GPIO35 | 通过 R79=220R |
| COM5 | GPIO42 | ESD: BZT52C3V3T-7 |
| COM6 | GPIO43 | ESD: BZT52C3V3T-7 |
| COM7 | GPIO26 | ESD: BZT52C3V3T-7 |
| COM8 | GND | - |

---

## 4. 基础外设API

### 4.1 GPIO
`python
from machine import Pin
led = Pin(26, Pin.OUT)       # COM7 / 蓝色LED
key = Pin(46, Pin.IN, Pin.PULL_UP)  # KEY1
led.value(1)
`

### 4.2 UART 串口
`python
from machine import UART
uart = UART(UART.UART1, 115200)
uart.write(b"Hello K230!\\n")
data = uart.read()
`

### 4.3 I2C
`python
from machine import I2C, Pin
i2c = I2C(I2C.I2C0, freq=100000, sda=Pin(0), scl=Pin(1))
devices = i2c.scan()
`

### 4.4 PWM
`python
from machine import PWM, Pin
pwm = PWM(Pin(26))
pwm.freq(1000)
pwm.duty(512)
`

### 4.5 摄像头
`python
import sensor, image
sensor.reset()
sensor.set_pixformat(sensor.RGB565)
sensor.set_framesize(sensor.QVGA)
sensor.skip_frames(time=2000)
img = sensor.snapshot()
`

### 4.6 RGB LED
`python
from machine import LED
led = LED(43)  # WS2812B
led.rgb(255, 0, 0)  # 红色
`

### 4.7 蜂鸣器
`python
from machine import PWM, Pin
buzzer = PWM(Pin(42))  # COM5
buzzer.freq(2000)
buzzer.duty(512)
`

### 4.8 WDT
`python
from machine import WDT
wdt = WDT(0, 5000)
wdt.feed()
`

### 4.9 定时器
`python
from machine import Timer
def cb(t): print("tick")
tim = Timer(0)
tim.init(period=1000, mode=Timer.PERIODIC, callback=cb)
`

### 4.10 OLED
`python
from machine import I2C, Pin
import ssd1306
i2c = I2C(I2C.I2C0, freq=400000, sda=Pin(0), scl=Pin(1))
oled = ssd1306.SSD1306_I2C(128, 64, i2c)
oled.text("Hello K230!", 0, 0)
oled.show()
`

---

## 5. 图像处理API

图像格式: BINARY / GRAYSCALE / RGB565 / YUV422 / ARGB8888 / RGB888 / RGBP888 / YUV420

`python
import image
# 创建图像
img = image.Image(640, 480, image.RGB888)

# 绘制
img.draw_line(x0, y0, x1, y1, color=(255,0,0))
img.draw_circle(cx, cy, r, color=(0,255,0))
img.draw_rectangle(x, y, w, h, color=(0,0,255))
img.draw_string(x, y, "Hello", color=(255,255,255))
img.draw_string_advanced(x, y, char_size, str, color, font)  # 中文

# 几何
img.lens_corr(1.8)     # 畸变校正
img.rotation_corr()    # 旋转校正

# 检测
blobs = img.find_blobs([threshold])
lines = img.find_lines()
circles = img.find_circles()
rects = img.find_rects()
keypoints = img.find_keypoints()
qr = img.find_qrcodes()
apriltags = img.find_apriltags()
faces = img.find_features()

# NumPy 互操作
arr = img.to_numpy_ref()
`

---

## 6. AI Pipeline 开发

架构: Camera -> [通道1] -> Display; [通道2] -> AI 推理 -> 叠加显示

`python
from libs.PipeLine import PipeLine, ScopedTiming
from media.media import *

pl = PipeLine(rgb888p_size=[1920,1080], display_size=[1920,1080],
              display_mode='hdmi', debug_mode=0)
pl.create()

while True:
    with ScopedTiming("total", 1):
        img = pl.get_frame()   # numpy ndarray CHW
        # AI 推理和绘图 ...
        pl.show_image()

pl.destroy()
`

AI Demo 程序清单 (16.AI/): ai_chat, audio_chat_tts, voice_recognition, photo_ai_analysis, drawing_ai_analysis, simple_ai_chat, k230_oss_test, tts_demo, upload_image

---

## 7. 代码目录结构

| 目录/文件 | 功能 |
|-----------|------|
| 01.start/ | 入门例程 |
| 02.Basic/ (19个) | fpioa/rgb/buzzer/key/uart/i2c/pwm/wdt/timer/fft/sha256/aes/thread/file/Image/touch/sensor/snapshot |
| 03.Drawing/ (8个) | 线条/圆形/矩形/椭圆/箭头/十字/文字/关键点 |
| 04.find/ (3个) | 线段/矩形/圆形检测 |
| 05.color/ (3个) | 红色追踪/颜色追踪/颜色识别 |
| 06.find_apriltags/ | AprilTag 识别 |
| 07.find_qrcodes/ | 二维码识别 |
| 08.chart/ | AI 字符/数字识别 |
| 09.face/ | 人脸检测 |
| 10.tracking/ | 目标追踪 |
| 11.AI/ (8个) | 人脸检测/手势/目标/关键点/跌倒/手掌 |
| 12.AI_expand/ (6个) | 笑脸/身份证/OCR/光照/眼球/口罩 |
| 13.lvgl/ | LVGL GUI |
| 14.export/ | STM32/MSPM0 C 底盘工程 |
| 15.touch/ | 触摸交互 |
| 16.AI/ (7个) | AI 对话/语音/图片分析 |
| 17.DVP/ | DVP 摄像头 |

---

## 8. 常见问题

Q1: K230 无法连接 canMV IDE?
A: 安装 zadig 驱动, 使用 USB3.0 接口, 更换数据线

Q2: 固件烧录失败?
A: 烧录时勿插 TF 卡, 解压路径无中文, 检查固件完整性

Q3: 摄像头不显示?
A: 检查 FPC 排线, sensor.reset() 参数正确, 加长 skip_frames

Q4: 串口无输出?
A: 检查 TX-RX 交叉连接, 确认波特率 115200, J4 为 3.3V

Q5: RGB LED 不亮?
A: GPIO43 连接正确, WS2812B 需严格时序, 用 machine.LED

---

## 附录: 程序文件统计

| 类型 | 数量 |
|------|------|
| Python 源文件 | 252+ |
| C/H 源文件 | 384+ |
| PDF 文档 | 57+ |
| 外部底盘工程 | MSPM0 + STM32 |

*文档综合了: K230_v1.0 原理图(11页), FPIOA手册, PipeLine API手册, 图像处理API手册(64页), 快速入门指南, 基础例程19个, AI例程20+个, 252+个Python源文件*
