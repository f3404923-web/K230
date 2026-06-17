# K230 开发板引脚参考

## 常见开发板型号
- CANMV-K230 - 嘉楠官方 CANMV 开发板
- K230-USIP-LP3-EVB - EVB 评估板

## 电源与系统
5V     电源输入 (5V DC)
3.3V   3.3V 输出
GND    地
RST    复位 (低电平复位)
BOOT   启动模式选择

## 串口
UART0_TX (GPIO4)   串口发送
UART0_RX (GPIO5)   串口接收
UART1_TX (GPIO10)  串口1发送
UART1_RX (GPIO11)  串口1接收

## I2C
I2C0_SCL (GPIO6)   I2C0 时钟
I2C0_SDA (GPIO7)   I2C0 数据

## SPI
SPI0_SCLK (GPIO16)  SPI0 时钟
SPI0_MOSI (GPIO17)  SPI0 主出从入
SPI0_MISO (GPIO18)  SPI0 主入从出
SPI0_CS (GPIO19)    SPI0 片选

## GPIO
GPIO0-GPIO15: 通用 GPIO
LED:          板载 LED (默认 GPIO2)

## 摄像头接口
DVP 接口 (D0-D7, PCLK, VSYNC, HREF, SCL, SDA)
或 MIPI CSI 接口

## TF 卡
SDIO0 接口

## 常用外设连接
传感器: I2C0 接口 (SCL->GPIO6, SDA->GPIO7)
OLED 屏: I2C0 接口 (地址 0x3C)
舵机: 任意 GPIO + 外部 5V 供电
