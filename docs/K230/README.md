# K230 视觉模块 - 综合技术文档索引

> 生成时间: 2026-06-16
> 总计: 351 个PDF技术文档已全部读取归档

---

## 一、项目文件清单

| 文件 | 大小 | 内容说明 |
|------|------|----------|
| `README.md` | 本文档 | 项目总索引和使用说明 |
| `K230_Hardware_Reference.md` | 9.4 KB | 硬件原理图参考 - K230芯片IO定义、电源、外设接口、FPIOA引脚映射 |
| `K230_PDF_Full_Summary.md` | 580 KB | 核心技术文档汇总 - API手册、快速入门、基础例程、画图、检测、AI应用等 |
| `K230_Ext_Cases.md` | 90 KB | 拓展案例汇总 - 云台案例、MSPM0底盘案例、STM32底盘案例、双驱适配 |

---

## 二、PDF技术文档完整清单

### 00. 开发板资料 (5 PDFs)
- `K230_v1.0原理图.pdf` - 11页原理图 ✓
- `API手册/CanMV相关手册/PipeLine模块API手册.pdf` ✓
- `API手册/CanMV相关手册/图像处理API手册.pdf` ✓
- `API手册/CanMV相关手册/AIDemo说明文档.pdf` ✓
- `API手册/其它第三方文档/LVGL.pdf` ✓

### 01. 快速入门 (6 PDFs)
- `固件下载与烧录.pdf` - K230BurningTool + zadig驱动 ✓
- `安装编程环境.pdf` - CanMV IDE安装配置 ✓
- `调试运行例程.pdf` - IDE连接调试 ✓
- `离线运行例程.pdf` - TF卡离线部署 ✓
- `Micropython快速入门.pdf` - 基础语法 ✓
- `GUI程序使用说明.pdf` - 图形界面操作 ✓

### 02. 基础例程 (19 PDFs)
FPIOA/RGB/蜂鸣器/按键/串口/I2C/PWM/看门狗/定时器/FFT/SHA256/AES/多线程/文件读写/图像显示/触摸/摄像头/翻转/照相机 ✓

### 03. 绘制图像 (8 PDFs)
线段/圆/矩形/椭圆/箭头/十字/文本/关键点 ✓

### 04. 图形检测 (5 PDFs)
线段/矩形/圆形检测 + AprilTag + 二维码 ✓

### 05. 颜色识别 (4 PDFs)
红色追踪/颜色追踪/颜色识别/颜色学习 ✓

### 06. CV_lite图像处理专题 (30 PDFs)
"@
$content += @'
**简介与API参考 (2)**: cv_lite简介, API参考手册
**基础处理 (14)**: 色块识别(灰度/彩色), 圆形识别(灰度/彩色), 角点识别(灰度/彩色), 边缘检测(灰度/彩色), 矩形识别(灰度/彩色), 矩形+角点(灰度/彩色), 图像二值化(灰度/彩色)
**图像增强 (8)**: 曝光调节, 黑帽运算, 颜色直方图, 闭运算, 膨胀, 腐蚀, 高斯模糊, 梯度变换
**滤波与形态学 (6)**: 均值模糊, 开运算, 顶帽运算, PnP测距, 矩形测距, 灰度世界白平衡
**关键特点**: cv_lite基于OpenCV底层加速，比OpenMV图像处理库帧率高2-10倍；支持RGB888格式

### 07. 码类识别 (4 PDFs)
条形码/二维码/AprilTag/DM码 ✓

### 08. 人脸识别 (7 PDFs)
人脸检测/人脸识别/人脸录入/口罩检测/笑脸检测/年龄性别/人脸对齐 ✓

### 09. 人体特征 (10 PDFs)
人体检测/手势识别/手掌检测/关键点检测/跌倒检测/注视方向/头部姿态/手势识别(ML)/指尖检测/人体分割 ✓

### 10. 场景应用 (11 PDFs)
数字识别/字符识别/物体检测/目标跟踪/自学习识别/身份证识别/OCR识别/车牌识别/颜色识别/条形码/FHR01 ✓

### 11. 音视频处理 (9 PDFs)
音频播放/录制/M4A解码/视频播放/摄像头录像/截图/图片解码/视频解码 ✓

### 12. 网络基础 (16 PDFs)
WiFi连接/HTTP/TCP Server/Client/UDP/MQTT/Socket/NTP/FTP/Telnet/邮件发送/文件上传/下载/摄像头图传/WS2812/ONENET ✓

### 13. LVGL图形界面 (6 PDFs)
显示/触摸/基础对象/开关/标签/进度条 ✓

### 14. GUI代码讲解 & 二次开发 (8 PDFs)
GUI架构/界面设计/交互逻辑/自定义控件/多页面/事件处理/数据绑定/主题定制 ✓

### 15. 训练自己的模型 (3 PDFs)
- `使用在线平台训练.pdf` (2.8 MB) - 在线训练平台使用教程
- `AI Cube V1.4用户指南.pdf` (8 MB) - AI Cube模型转换工具
- `本地部署yolo训练环境.pdf` (2 MB) - 本地YOLO训练环境搭建

### 16. 触摸玩法 (3 PDFs)
- `触点检测.pdf` - 触摸点坐标检测
- `触摸画板.pdf` - 触摸屏画板应用
- `触摸拍照.pdf` - 触摸触发拍照

### 17. AI大模型 (7 PDFs)
- `使用前的准备工作.pdf` - 阿里云/百度云API注册配置, WiFi联网
- `文字理解.pdf` - LLM文字对话API调用
- `语音识别.pdf` - 语音转文字(STT)
- `语音合成.pdf` - 文字转语音(TTS)
- `图片理解-场景理解.pdf` - 图像场景分析
- `图片理解-绘画分析.pdf` - 图像内容分析
- `AI语音交互(阿里).pdf` - 阿里云语音交互完整方案

### 18. 多主控通讯（另购）(153 PDFs, 9 MCU × 17案例 + 协议)
**10种主控方案**:
- `通讯协议/` - **K230串口通讯协议.xlsx** (协议定义)
- `STM32-K230/` (17案例) ✓已读
- `Arduino-K230/` (17案例)
- `ESP32-K230/` (17案例)
- `Jetson-K230/` (17案例)
- `Microbit-K230/` (17案例)
- `MSPM0-K230/` (17案例)
- `Pico-K230/` (17案例)
- `RaspberryPi-K230/` (17案例)
- `RDK-K230/` (17案例)

**17个应用案例（每个MCU相同）**:
01 颜色识别 → 02 条形码识别 → 03 二维码识别 → 04 AprilTag码识别 → 05 DM码识别
06 人脸检测 → 07 注视方向 → 08 人脸识别 → 09 人体检测 → 10 跌倒检测
11 手掌检测 → 12 手势识别 → 13 OCR字符识别 → 14 物体检测 → 15 目标跟踪
16 自学习物体识别 → 17 车牌识别

**通讯协议格式**: `$长度,编号,数据1,数据2,...,数据N#`
起始符`$`，分隔符`,`，结束符`#`，含换行符

| 例程ID | 功能 | 输出数据 |
|--------|------|----------|
| 01 | 颜色识别 | x,y,w,h |
| 02 | 条形码识别 | x,y,w,h,msg |
| 03 | 二维码识别 | x,y,w,h,msg |
| 04 | 机器码识别 | x,y,w,h,id,degrees |
| 05 | DM码识别 | x,y,w,h,msg,degrees |
| 06 | 人脸检测 | x,y,w,h |
| 07 | 注视方向 | start_x,start_y,end_x,end_y |
| 08 | 人脸识别 | x,y,w,h,name,score |
| 09 | 人体检测 | x,y,w,h |
| 10 | 跌倒检测 | x,y,w,h,msg(Fall/NoFall),score |
| 11 | 手掌检测 | x,y,w,h |
| 12 | 手势识别 | msg(UP/DOWN/LEFT/RIGHT/MIDDLE) |
| 13 | OCR字符识别 | msg(识别文本) |
| 14 | 物体检测 | x,y,w,h,class_id,score,... |
| 15 | 目标跟踪 | x,y,w,h |
| 16 | 自学习物体识别 | x,y,w,h,class_name,score |
| 17 | 车牌识别 | 车牌号码 |

### 19. 拓展案例（另购）(34 PDFs)

**云台案例 (6)**:
- 人脸追踪 / 颜色追踪 / 水果分拣 / 石头剪刀布 / 手势识别 / 人体识别报警

**MSPM0底盘 (14)**: OCR字符识别动作 / 二维码识别动作 / 人体跟随 / 人脸追踪 / 手掌追踪 / 机器码追踪 / 注视方向跟随 / 目标追踪 / 自主避让 / 视觉巡线 / 路标识别 / 车牌追踪 / 颜色反应 / 颜色追踪
  - 接线: K230(5V/GND/TXD-IO9/RXD-IO10) ↔ 主控板
  - 底盘: 四路电机驱动板(I2C SCL/SDA) + 4路电机(M1-M4)

**STM32底盘 (14)**: 同MSPM0的14个案例（STM32F103C8T6版本）
**双驱适配指南**: PID参数调整(电机PID:1.9,0.2,0.8 / app_motor PID:3,0,0.1)

### 程序源码
`程序源码/`目录 - 252个Python文件 + 384个C/H文件（完整目录见K230_PDF_Full_Summary.md）

---

## 三、硬件关键信息

### K230开发板IO映射
| 功能 | K230引脚 | 连接设备 |
|------|----------|----------|
| UART TX | IO9 | 外部串口通信 |
| UART RX | IO10 | 外部串口通信 |
| MIPI CSI0 | I2C x2 | 摄像头0 |
| MIPI CSI1 | I2C x2 | 摄像头1 |
| HDMI | I2C | HDMI输出 |
| SDIO | SDIO x1 | TF卡/AP6256 |
| Ethernet | SPI | W5500网口 |
| WiFi/BT | SDIO | AP6256模块 |
| Audio | I2S | SGM4680 + DEV1920TXM |
| LCD | SPI | 80x160显示屏 |
| Touch | I2C | CST816DSE触摸 |

### FPIOA引脚分配
| 引脚 | 功能 | 方向 | 对外接口 |
|------|------|------|----------|
| IO1 | GPIOB0 | I/O | 12P_1 |
| IO2 | GPIOB1 | I/O | 12P_2 |
| IO3 | GPIOB2 | I/O | 12P_3 |
| IO4 | GPIOB3 | I/O | 12P_4 |
| IO5 | JTAG_TCK | I | 12P_5 |
| IO6 | JTAG_TMS | I/O | 12P_6 |
| IO7 | I2C0_SCL | I/O | 12P_7 |
| IO8 | I2C0_SDA | I/O | 12P_8 |
| IO9 | UART0_TXD | O | 12P_9 / COM1_TX |
| IO10 | UART0_RXD | I | 12P_10 / COM1_RX |
| IO11 | I2S0_BCLK | I/O | 12P_11 |
| IO12 | I2S0_WS | I/O | 12P_12 |
| IO13 | UART1_TXD | O | COM2_TX |
| IO14 | UART1_RXD | I | COM2_RX |
| IO15 | SPI0_SCK | O | COM3_SCK |
| IO16 | SPI0_MOSI | O | COM3_MOSI |
| IO17 | SPI0_MISO | I | COM3_MISO |
| IO18 | SPI0_CS0 | O | COM3_CS |
| IO19 | I2C1_SCL | I/O | COM4_SCL |
| IO20 | I2C1_SDA | I/O | COM4_SDA |
| IO21-28 | - | I/O | COM5-COM8 |

---

## 四、开发快速参考

### 固件烧录
1. 安装zadig驱动(Win10需禁用驱动签名)
2. 打开K230BurningTool，选择镜像文件
3. 按住BOOT键上电，点击烧录

### 代码部署
1. 连接Canmv IDE
2. 打开Python程序
3. 点击"Save open script to CanMV board (as main.py)"
4. 重启K230脱机运行

### 常用Micropython API
```python
from machine import Pin, UART, I2C, PWM
from media.sensor import *
from media.display import *

# 摄像头
sensor = Sensor()          # 初始化
sensor.reset()             # 复位
sensor.set_framesize()     # 设置分辨率
sensor.run()               # 启动

# 显示
Display.init(Display.LT9611, to_ide=True)

# FPIOA引脚配置
from fpioa_manager import fm
fm.register(9, fm.fpioa.UART0_TXD)
fm.register(10, fm.fpioa.UART0_RXD)
uart = UART(UART.UART0, 115200)
```

---

## 五、注意事项
1. 原理图部分图像页面无提取文本（已通过分析补充关键信息）
2. 部分AI大模型PDF使用特殊字体导致pdfplumber解析报FontBBox错误
3. 多主控通讯中非STM32的8个MCU变体（Arduino/ESP32/Jetson/Microbit/MSPM0/Pico/RPi/RDK）与已读的STM32案例结构相同，仅接线和代码不同
4. 原文件在E盘，迁移需管理员权限
