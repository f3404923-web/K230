# K230 视觉模块 - 全部PDF技术文档汇总

> 总量: 53 个PDF | 生成日期: 2026-06-16

---

## K230_v1.0原理图

**页数:** 11

### 第1页

```
1 2 3 4 5 6 7 8
B1 GND GND A12
B B B B B B 7 4 6 8 9 5 V C D D S V B B B C N P U 2 U U 2 2 ( 2 ( S S D D + -) ) V V S D B B B C D U U N U C P S S 1 1 1 1 A A A A A A 9 4 5 6 7 8 B12 GND GND A1
Size Number Revision
Date: 2025/5/28 Sheet of
File: E:\K230\0329\04 Power USB-C.SchDoc Drawn By:
1 2 3 4 5 6 7 8
TYPE-C接口输入
GND GND R1
5.1K VDD_5V VDD_5V USB0_P USB0_N USB0_N USB0_P VDD_5V VDD_5V R2 5.1K GND GND
TYPE-C16PIN
4 1 3 2 D1 PRTR5V0U2X
N_0BSU
P_0BSU
USB2.0_ESD保护
```

### 第2页

```
1 2 3 4 5 6 7 8
0.8V电源
VDD_5V CUOU11 CLOL11
P P P P I I I I C C C C 4 4 4 4 0 0 0 0 1 2 1 2 1 CCO 0 C44 4 PP P P P I I I I C C C C 5 5 5 5 0 0 0 0 1 2 1 2 C 2 COC 2 55 6PP P P P I I I I C C C C 6 6 6 6 0 0 0 0 1 2 1 2 C 2 CO 2 C66 6 P P P P P I I I I R R R R 3 3 3 3 0 0 0 0 1 2 1 2 CR 1 OR 0 33 K GND 4 2 P P P P PP 1I I I I II U U U U UU 1 1 1 1 11 0 0 0 0 00 1 4 1 4 22 V G E I N N N D F L B XP PP PI II IU UU U1 11 10 00 0 5 33 55 3 PPIILL110011 2 .2U PP H IILL110022 P PP PI II IC CC C7 77 70 00 01 22 1 C 4 CO 7 C77 P P P P P I I I I R R R R 4 4 4 4 0 0 0 0 1 2 1 2 CR 3 OR 3 44 . 2 PPII K RR55 C 00 RO 22 R 55 1 PP 0 IIRR 0 5500 K 11 P P P P I I I I C C C C 1 1 1 1 0 0 0 0 1 2 1 2 1 CCO 0 C11 4 PP P P P I I I I C C C C 2 2 2 2 0 0 0 0 1 2 1 2 CC 2 OC 2 22 6 P P P P P I I I I C C C C 3 3 3 3
```

### 第3页

```
1 2 3 4 5 6 7 8
B B C C
Size Number Revision
Date: 2025/5/28 Sheet of
File: E:\K230\0329\06 K230 POWER.SchDoc Drawn By:
1 2 3 4 5 6 7 8
3 6 9 3 0 3 0 1 3 5 2 3 4 5 6 9 0 6 1 1 1 1 2 1 9 1 1 1 1 4 6 7 8 1 1 1 1 1 1 4 6 1 1 A A A B B C D D D D D E E E E E E E E E E F F F F
S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S V V V V V V V V V V V V V V V V V V V V V V V V V
V V V V V V V V V V V V V V V V V V V V V V V V V V V V V V V V V V V V V V V V V V V V V V V V V V V S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S S G G G G G H H H H H H J J J J K K K K K K K K L L L L L L M M M M M M N 
```

### 第4页

```
1 2 3 4 5 6 7 8
32K768_OUT Y1 32K768_IN 3 3 2 2 2 4 K K M 7 7 h 6 6 z 8 8 _ _ _ IN I O N UT W W I I F F I I _ _ R CL E K GON C36X321532768KGD2SI C37 24M_OUT W W I I F F I I _ _ C D M 0 D 20P 20P RSTN WIFI_D1 GND GND GND W W I I F F I I _ _ D D 2 3 BOOT0 BOOT1 高速晶振 C40 B 12P USB0_P B X1 USB0_N GND 4 3 24M_OUT 24Mhz_IN 1 2 GND 3225-24MHz R28 30K C42 VDD_5V 12P R30 200R GND ADC_1V8_POWER VDD_1V8 C45 GND GND VDD_1V8 VDD_1V8 VDD_1V8 104P R32 R33 R34 100K 100K 100K GND MIC_PR MIC_NR RSTN BOOT0 BOOT1 HP_OUTL C46 R37 R38 HP_OUTR 104P NC NC MIC_BIAS GND GND GND C51 C50 C 104P 475P C
1 4 5 3 2
Size Number Revision
Date: 2025/5/28 Sheet of
File: E:\K230\0329\07 K230 BOOT.SchDoc Drawn By:
1 2 3 4 5 6 7 8
6 7 8 9
AB类音频功放 C43 GND 104P
U12 TPA6211A1DGNR SPKN SPKL
MIC MIC_BIAS R162K MIC_PR C38 475P 1 + C3
```

### 第5页

```
1 2 3 4 5 6 7 8
B W Y W Y 1 1 W W W Y Y Y N N R R U U 1 1 0 0 7 8 9 7 8 9 6 7 8 9 6 7 1 1 M M M M M M M M M M A A A A M M I I I I I I I I I I V V V V I I P P P P P P P P P P D D D D P P I I I I I I I I I I D D D D I I _ _ _ _ _ _ _ _ _ _ 0 1 0 1 _ _ T T T T T T T T T T P P P P A R X X X X X X X X X X 8 8 8 8 T E 1 1 0 0 0 1 1 0 0 0 _ _ _ _ B X _ _ _ _ _ _ _ _ _ _ M M M M T D D C D D D D C D D I I I I 3 2 L 0 1 3 2 L 0 1 P P P P _ _ K _ _ _ _ K _ _ I I I I N P _ P N P N _ N P N P M M M M M M I I I M M M M M M I I I M M M M M M P P P I I I I I I P P P I I I I I I I I I P P P P P P I I I P P P P P P _ _ _ I I I I I I _ _ _ I I I I I I R R R _ _ _ _ _ _ R R R _ _ _ _ _ _ X X X R R R R R R X X X R R R R R R 2 1 0 X X X X X X 2 0 1 X X X X X X _ _ _ 2 2 0 0 1 1 _ _ _ 2 2 0 1 0 1 C C C _ _ _ _ _ 
```

### 第6页

```
1 2 3 4 5 6 7 8
VDD_3V3 R13 VDDIO_BANK0 VDDIO_BANK3 H6 VDD_3V3
B W V Y U V W U T U Y V T 1 1 1 1 1 1 1 1 1 1 1 1 5 5 5 4 4 4 2 3 3 4 3 2 G G G G G G G G G G G G P P P P P P P P P P P P I I I I I I I I I I I I O O O O O O O O O O O O 2 3 4 5 6 7 8 9 1 1 1 1 / / / / / / / / 0 1 2 3 J J J J J P P P / / / / T T T T T W W W 3 3 3 M A A A A A M M M D D D _ G G G G G 2 3 4 _ _ _ C _ _ _ _ _ / / / C C C L T T T T R I I U T T T K C D D M S I I A R R R 1 K I O S T C C R L L L / / / / / 4 4 T _ _ _ P P P P P _ _ 1 I O O U U U U U S S _ N U U L L L L L C D T / T T S S S S S L A X U 1 2 E E E E E D A / / _ _ _ _ _ / R U U C C C C C I T A A N N N N N I 1 R R T T T T T C _ T T R R R R R 1 R 2 2 0 1 2 3 4 _ X _ _ / / / / S D T R U U U U C / X X A A A A L I D D R R R R I / / T T T T C I I 1 1 2 2 1 I I _ _
```


## PipeLine API

**页数:** 4

### 第1页

```
5.1 PipeLine API
本手册旨在指导开发人员使用 MicroPython 开发 AI Demo 时，构建完整的 Media 流程，实现从
Camera 获取图像和显示 AI 推理结果的功能。该模块封装了单摄双通道默认配置，一路将 Camera 的图
像直接送给 Display 模块显示；另一路使用 get_frame 接口获取一帧图像供 AI 程序使用。
2. API
2.1 init
PipeLine 构造函数，初始化 AI 程序获取图像的分辨率和显示相关的参数。
from libs.PipeLine import PipeLine
pl=PipeLine(rgb888p_size=[1920,1080],display_size=
[1920,1080],display_mode='hdmi',debug_mode=0)
参数名称 描述 / 输 说明
AI 程序的输入图像分辨率，list类型，包 默认[224,224]，根据
rgb888p_size 输入
括宽高，如[1920,1080] AI 程序决定
显示分辨率，list类型，包括宽高，如 默认[1920,1080]，根
```

### 第2页

```
2.2 create
PipeLine 初始化函数，初始化 Media 流程中的 Sensor/Display/OSD配置。
pl.create()
参数名 输入 /
Sensor实
sensor 输入 可选，不同开发板有默认配置
水平镜像 可选，默认为 None,根据不同开发板默认配；设置时为
hmirror 输入
参数 bool类型，设为True或False
垂直翻转 可选，默认为 None,根据不同开发板默认配置；设置时为
vflip 输入
参数 bool类型，设为True或False
sensor 帧
fps 输入 可选，默认60，设置Sensor的帧率
返回值 描述
```

### 第3页

```
2.4 show_image
将在 pl.osd_img 上绘制的 AI 结果在 Display 上叠加显示。pl.osd_img 是 create 接口初始化的一
帧格式为 image.ARGB8888 的空白图像，用于绘制 AI 结果。
pl.show_image()
返回值 描述
2.5 destroy
反初始化PipeLine实例。
img=pl.destroy()
返回值 描述
以下为示例程序：
from libs.PipeLine import PipeLine, ScopedTiming
from media.media import *
import gc
import sys,os
if __name__ == "__main__":
```

### 第4页

```
while True:
os.exitpoint() # 检查是否有退出信号
with ScopedTiming("total",1):
img = pl.get_frame() # 获取当前帧数据
print(img.shape)
gc.collect() # 垃圾回收
except Exception as e:
sys.print_exception(e) # 打印异常信息
finally:
pl.destroy() # 销毁PipeLine实例
上述代码中，通过pl.get_frame()接口获取一帧分辨率为rgb888p_size的图像，类型为
ulab.numpy.ndarray，排布为CHW。基于这段代码，您可以专注于 AI 推理部分的操作。
计时工具ScopedTiming
ScopedTiming 类在PipeLine.py模块内，是一个用来测量代码块执行时间的上下文管理器。上下
文管理器通过定义包含 __enter__ 和 __exit__ 方法的类来创建。当在 with 语句中使用该类的
```


## 图像处理API

**页数:** 64

### 第1页

```
3.11 API
图像处理 手册
此模块移植自 openmv，功能基本一致。详情请参考 官方文档。本文列出与官方 API 的差异部分以及新
增 API，同时包含部分原生 API 的参考。
类 Image
Image 类是机器视觉处理中的基础对象。此类支持从 Micropython GC、MMZ、系统堆、VB 区域等内
存区域创建图像对象。此外，还可以通过引用外部内存直接创建图像（ALLOC_REF）。未使用的图像对
象会在垃圾回收时自动释放，也可以手动释放内存。
支持的图像格式如下：
BINARY
GRAYSCALE
RGB565
YUV422
ARGB8888（新增）
RGB888（新增）
```

### 第2页

```
virtaddr：虚拟内存地址，仅适用于 VB 区域
poolid：VB 区域的池 ID，仅适用于 VB 区域
data：引用外部数据对象（可选）
# 在 MMZ 区域创建 ARGB8888 格式的 640x480 图像
img = image.Image(640, 480, image.ARGB8888)
# 在 VB 区域创建 YUV420 格式的 640x480 图像
img = image.Image(640, 480, image.YUV420, alloc=image.ALLOC_VB, phyaddr=xxx,
virtaddr=xxx, poolid=xxx)
# 使用外部引用创建 RGB888 格式的 640x480 图像
img = image.Image(640, 480, image.RGB888, alloc=image.ALLOC_REF,
data=buffer_obj)
手动释放图像内存：
del img
gc.collect()
phyaddr
```

### 第3页

```
copy_from
将 src_img 的内容复制到当前图像对象中。
image.copy_from(src_img)
copy_to
将当前图像对象内容复制到 dst_img。
image.copy_to(dst_img)
to_numpy_ref
将图像对象转换为 NumPy 数组，返回的 NumPy 数组与原图像对象共享内存。
image.to_numpy_ref()
支持的格式：GRAYSCALE、RGB565、ARGB8888、RGB888、RGBP888。
draw_string_advanced
增强版 draw_string，支持中文显示，并允许用户通过 font 参数自定义字体。
image.draw_string_advanced(x, y, char_size, str, [color, font])
实现有差异的方法
1.10.1 移除 crop 参数的 API
```

### 第4页

```
1.10.3 BINARY API
binary 新增了内存分配方式参数，仅在 copy=True 时生效。
1.10.4 POOL API
mean_pooled 和 midpoint_pooled 方法新增了内存分配方式参数。
1.10.5
其他图像算法
这些算法仅支持原生图像格式，RGB888 格式需转换后方可使用。
image.width()
返回图像的宽度，以像素为单位。
height
image.height()
返回图像的高度，以像素为单位。
format
image.format()
返回图像的格式，可能的值包括：
```

### 第5页

```
get_pixel() 和 set_pixel() 是操作Bayer模式图像的唯一方法。Bayer模式图像是一种特殊的
格式，在偶数行包含 R/G/R/G/...，奇数行包含 G/B/G/B/... 像素，每个像素占用8位。
set_pixel
image.set_pixel(x, y, pixel)
设置图像指定位置 (x, y) 的像素值：
对于灰度图像，设置灰度值。
对于RGB图像，设置为RGB888格式的元组 (r, g, b)。
不支持压缩图像。
get_pixel() 和 set_pixel() 是操作Bayer模式图像的唯一方法。
mean_pool
image.mean_pool(x_div, y_div)
将图像划分为 x_div * y_div 的矩形区域，并计算每个区域的平均值，返回包含这些平均值的修改后
该方法可用于快速缩小图像。
不支持压缩图像和Bayer图像。
mean_pooled
```

### 第6页

```
to_grayscale
image.to_grayscale([copy=False])
将图像转换为灰度图像。如果 copy=True，会在堆上创建新的图像副本。返回图像对象。
to_rgb565
image.to_rgb565([copy=False])
将图像转换为RGB565格式彩色图像。如果 copy=True，会在堆上创建新的图像副本。返回图像对象。
to_rainbow
image.to_rainbow([copy=False])
将图像转换为彩虹色图像。返回图像对象。
compress
image.compress([quality=50])
以指定的质量 quality（0-100）对图像进行JPEG压缩。
compress_for_ide
image.compress_for_ide([quality=50])
对图像进行压缩，并格式化以便在OpenMV IDE中显示。
```


## AIDemo说明

**页数:** 60


## LVGL GUI

**页数:** 995

### 第1页

```
LVGL Documentation 8.3
LVGL community
May 06, 2024
```

### 第2页

```
CONTENTS
1 Introduction 2
1.1 Keyfeatures . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 2
1.2 Requirements . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
1.3 License . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
1.4 Repositorylayout . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
1.5 Releasepolicy. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
1.6 FAQ . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4
2 Examples 8
2.1 Getstarted . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
```

### 第3页

```
5.6 Layers. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 378
5.7 Events. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 380
5.8 Inputdevices . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 388
5.9 Displays . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 398
5.10 Colors . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 404
5.11 Fonts . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 413
5.12 Images . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
```

### 第4页

```
11.5 v8.3.73May2023 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 902
11.6 v8.3.63April2023 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 903
11.7 v8.3.57February2023 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 904
11.8 v8.3.415December2022 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 904
11.9 v8.3.306October2022 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 905
11.10 v8.3.227September2022 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 905
11.11 v8.3.125July2022 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 906
11.12 v8.3.06
```

### 第5页

```
LVGLDocumentation8.3
PDFversion: LVGL.pdf
CONTENTS 1
```

### 第6页

```
CHAPTER
INTRODUCTION
LVGL(LightandVersatileGraphicsLibrary)isafreeandopen-sourcegraphicslibraryprovidingeverythingyouneed
tocreateanembeddedGUIwitheasy-to-usegraphicalelements,beautifulvisualeffectsandalowmemoryfootprint.
1.1 Key features
• Powerfulbuildingblockssuchasbuttons,charts,lists,sliders,images,etc.
• Advancedgraphicswithanimations,anti-aliasing,opacity,smoothscrolling
• Variousinputdevicessuchastouchpad,mouse,keyboard,encoder,etc.
• Multi-languagesupportwithUTF-8encoding
• Multi-displaysupport,i.e. usemultipleTFT,monochromedisplayssimultaneously
• FullycustomizablegraphicelementswithCSS-likestyles
• Hardwareindependent: usewithanymicrocontrollerordisplay
• Scalable: abletooperatewithlittlememory(64kBFlash,16kBRAM)
• OS,externalmemoryandGPUaresupportedbutnotrequired
• Singleframeb
```


## 固件下载与烧录

**页数:** 5

### 第1页

```
K230固件下载与烧录
K230固件下载与烧录
关于 CanMV K230固件
连接K230设备
安装K230驱动
安装烧录工具
配置烧录工具
关于 CanMV K230固件
1. 什么是固件？
可以理解为手机或者电脑的系统。
2. 什么情况下需要烧录固件？
如果购买的套餐不带TF卡，则需要自己准备一张大于4G的TF卡，烧录固件到TF卡，再将TF卡插入
TF卡槽才可以使用K230视觉模块。如果购买的套餐有带TF卡，则出厂已经烧录好固件，插上TF卡
槽即可使用。
3. 是否可以烧录第三方的固件？
```

### 第2页

```
如果是首次连接，在设备管理器会显示K230 USB Boot Device为感叹号，需要先K230安装驱动。
注意：由于K230视觉模块功耗比较大，所以请使用USB3.0接口连接设备。
安装K230驱动
从K230视觉模块资料中下载驱动工具，名称为：zadig-2.9.exe。
双击运行文件，选择K230 USB Boot Device，然后点击Install Driver开始安装驱动。
注意：此工具只需要安装一次驱动即可。
安装驱动后重新插拔K230视觉模块，可以看到感叹号已经消失，说明驱动安装完毕。
安装烧录工具
从K230视觉模块资料中下载烧录工具，名称为：K230BurningTool-Windows.zip
解压文件后，找到K230BurningTool.exe文件，双击打开即可。
注意解压的路径不要有中文。
配置烧录工具
点击【打开】按钮，选择刚刚解压到的固件，需要确认image前面已打勾。
```

### 第3页

```
在【目标介质】选择【SD Card】
此时需要将准备好的TF卡插入到K230视觉模块的TF卡槽上里，然后点击【开始】按钮，即可烧录固件。
```

### 第4页

```
等待烧录进度条到达100%，点击【确认】按钮，即可烧录完成。
此时重新插拔K230视觉模块的type-C线重新上电。
注意：由于烧录后首次连接需要初始化TF卡的内容，系统可能会弹出无法识别USB设备的问题，重新插
拔K230视觉模块的type-C重新连接即可。
```

### 第5页

```
重新连接后，在设备管理器的端口出现OpenMV Cam USB COM Port设备号即表示设备运行成功。
```


## 安装编程环境

**页数:** 5

### 第1页

```
安装编程环境：CanMV IDE for K230
安装编程环境：CanMV IDE for K230
安装CanMV IDE for K230
使用浏览器打开 Yahboom K230 教程官网： K230视觉模块
点击右上角的资料汇总下载
安装CanMV IDE for K230
我们打开【0.开发板资料】目录，找到名称为canmv-ide-for-k230_v4.0.7.exe的安装程序
点击【下一步 (N)】
```

### 第2页

```
点击 Browse 可以选择安装目录，为了减少出现异常的可能，请选择一个 不包含中文 的路径
勾选 “我接受此许可”， 点击下一步
后续页面直接点击 【下一步 (N)】和 【安装】即可
```

### 第3页

```
安装完成后，CanMV IDE会自动启动
```

### 第4页

```
① 区域用来控制 【连接/断开K230】 / 【启动程序】/ 【终止程序】
② 区域是一个串行终端按钮，点击此按钮会打开CanMV自带的串行终端。代码中我们的异常 / 报错 /
print() 方法的输出都会在这里显示
③ 区域是一个帧缓冲区，可以理解为一块虚拟的K230的屏幕，可以帮助我们在没有屏幕的情况下，方便
的查看、调试 K230的图像输出。
为什么有时候点击 【终止程序】程序没有停下来？
答：点击终止按钮时，实际上会触发一个IDE Interrupt 的 Exception，一般情况下程序会自行终
止。但如果代码中涉及到了多线程，或是代码存在阻塞 / 异常捕获等行为，程序有可能会无法完全
结束。此时可以长按复位 （RST）键，等待 K230 断开与上位机（电脑）的连接
如何让 K230 插到电脑上时开启(/取消)自动连接到 CanMV IDE ?
开启/关闭工具栏的【工具】-》【自动重新连接到 CanMV】
```


## 调试运行例程

**页数:** 6

### 第1页

```
调试运行例程
调试运行例程
运行例程步骤
1. 打开CanMV IDE
2. 将K230通过USB线连接至电脑
3. 运行例程代码
本节教程我们将学习如何使用CanMV IDE调试运行例程代码
再开始本节教程之前，请确保已经完成前面章节中提到的CanMV IDE的安装以及固件的烧录
运行例程步骤
1. CanMV IDE
双击运行我们安装好的CanMV IDE
点击区域 ② 打开串行终端
串行终端的作用是方便我们查看程序运行过程中的调试输出。开启或关闭串行终端不会影响到程序
```

### 第2页

```
将 通过 线连接至电脑
2. K230 USB
连接成功后，CanMV IDE 左下角的图标会发生变化
如果你没有开启【自动重新连接到CanMV】，则需要手动点击上面的按钮，等待CanMV IDE与K230建
如果已开启自动连接，则等待几秒后，CanMV IDE 能成功的连接到 K230，左下角变成如图所示的样子
运行例程代码
我们以人脸检测为例，打开我们下载的资料中【7.人脸识别 / 2.人脸检测】这个目录，找到
face_detection.py
我们双击打开该文件
1. 你可能看到的文件名是 face_detection，（没有.py）是因为你的电脑系统中没有设置显示文
```

### 第3页

```
强烈建议在开发的过程中打开该选项，不同操作系统的开启方法都不相同，这里以
win11为例
2. 如果你没有设置过py后缀默认的打开文件，可以选择用系统自带的记事本软件打开代码
```

### 第4页

```
我们选中所有的代码，按下键盘上的 Ctrl + C 组合键，复制全部代码
然后回到CanMV IDE中，清空默认的内容后，按下Ctrl + V，粘贴我们刚刚复制下来的代码
CanMV IDE中新建一份文件会带有默认的一些代码内容，在粘贴之前请先全选并删除这些默认的
粘贴成功后，点击左下角绿色的运行按钮，K230将执行人脸检测功能
```

### 第5页

```
点击左下角红色按钮后，可以退出人脸检测功能
至此，我们就成功的使用 K230 在线运行了一个程序了
通过前文提到的方式，我们成功的让K230在在线状态下（连接CanMV IDE）运行了一份人脸检测的代
码，此时代码并没有保存在K230上。
在实际场景中，我们经常需要将代码离线保存在K230中，并且希望K230在通电后就能自动运行相应的
```

### 第6页

```
这时候我们只需要在CanMV IDE中，点击工具栏的 【Save open script to CanMV board (as
main.py)】即可
1. 请在代码停止运行的情况下点击该按钮，否则可能保存失败
2. 如果希望删除自动运行的程序，只需要删除K230的/sdcard/目录下的main.py这个文件即可
```


## 离线运行例程

**页数:** 1

### 第1页

```
通过前文提到的方式，我们成功的让K230在在线状态下（连接CanMV IDE）运行了一份人脸检测的代
码，此时代码并没有保存在K230上。
在实际场景中，我们经常需要将代码离线保存在K230中，并且希望K230在通电后就能自动运行相应的
这时候我们只需要在CanMV IDE中，点击工具栏的 【Save open script to CanMV board (as
main.py)】即可
1. 请在代码停止运行的情况下点击该按钮，否则可能保存失败
2. 如果希望删除自动运行的程序，只需要删除K230的/sdcard/目录下的main.py这个文件即可
```


## MicroPython快速入门

**页数:** 13

### 第1页

```
1. Micropython
1. Micropython 快速入门
1.1 什么是 Micropython
1.2 Python3 基础知识
原始数据类型和运算符
流程控制和迭代器
1.3 Micropython其它相关API用法
1.1 Micropython
MicroPython 是编程语言 Python3 的精简高效实现，语法和 Python3 保持一致，但只实现了 Python
标准库的一小部分。MicroPython经过优化，适用于物联网 (IoT)、消费电子和嵌入式系统等领域。
python是一种弱类型的语言，语法高效简洁，在开始我们的K230使用之前，我们先来掌握一些基础的
python语法知识
1.2 Python3
本文内容基于 Louie Dinh的《10分钟快速熟悉Python3》，由 Geoff Liu 翻译
# 用井字符开头的是单行注释
```

### 第2页

```
35 / 5 # => 7.0
5 / 3 # => 1.6666666666666667
# 整数除法的结果都是向下取整
5 // 3 # => 1
5.0 // 3.0 # => 1.0 # 浮点数也可以
-5 // 3 # => -2
-5.0 // 3.0 # => -2.0
# 浮点数的运算结果也是浮点数
3 * 2.0 # => 6.0
7 % 3 # => 1
# x的y次方
2**4 # => 16
# 用括号决定优先级
(1 + 3) * 2 # => 8
# 用not取非
```

### 第3页

```
# 字符串用单引双引都可以
"这是个字符串"
'这也是个字符串'
# 用加号连接字符串
"Hello " + "world!" # => "Hello world!"
# 字符串可以被当作字符列表
"This is a string"[0] # => 'T'
# 用.format来格式化字符串
"{} can be {}".format("strings", "interpolated")
# 可以重复参数以节省时间
"{0} be nimble, {0} be quick, {0} jump over the {1}".format("Jack", "candle
stick")
# => "Jack be nimble, Jack be quick, Jack jump over the candle stick"
# 如果不想数参数，可以用关键字
"{name} wants to eat {food}".format(name="Bob", food="lasagna")
```

### 第4页

```
# 参考流程控制一段来学习异常处理
some_unknown_var # 抛出NameError
# 用列表(list)储存序列
li = []
# 创建列表时也可以同时赋给元素
other_li = [4, 5, 6]
# 用append在列表最后追加元素
li.append(1) # li现在是[1]
li.append(2) # li现在是[1, 2]
li.append(4) # li现在是[1, 2, 4]
li.append(3) # li现在是[1, 2, 4, 3]
# 用pop从列表尾部删除
li.pop() # => 3 且li现在是[1, 2, 4]
# 把3再放回去
li.append(3) # li变回[1, 2, 4, 3]
```

### 第5页

```
tup[0] # => 1
tup[0] = 3 # 抛出TypeError
# 列表允许的操作元组大都可以
len(tup) # => 3
tup + (4, 5, 6) # => (1, 2, 3, 4, 5, 6)
tup[:2] # => (1, 2)
2 in tup # => True
# 可以把元组合列表解包，赋值给变量
a, b, c = (1, 2, 3) # 现在a是1，b是2，c是3
# 元组周围的括号是可以省略的
d, e, f = 4, 5, 6
# 交换两个变量的值就这么简单
e, d = d, e # 现在d是5，e是4
# 用字典表达映射关系
empty_dict = {}
```

### 第6页

```
# 用del删除
del filled_dict["one"] # 从filled_dict中把one删除
# 用set表达集合
empty_set = set()
# 初始化一个集合，语法跟字典相似。
some_set = {1, 1, 2, 2, 3, 4} # some_set现在是{1, 2, 3, 4}
# 可以把集合赋值于变量
filled_set = some_set
# 为集合添加元素
filled_set.add(5) # filled_set现在是{1, 2, 3, 4, 5}
# & 取交集
other_set = {3, 4, 5, 6}
filled_set & other_set # => {3, 4, 5}
# | 取并集
filled_set | other_set # => {1, 2, 3, 4, 5, 6}
```


## GUI程序使用说明

**页数:** 15

### 第1页

```
程序使用说明
GUI 程序使用说明
硬件接口测试
修改锁屏图像
LLM 大语言模型
自定义APP名称 / 图标 / 功能
常见问题说明
为方便大家快速的体验 YAHBOOM K230 的功能，带屏幕版本的镜像内置了一个开机自启的GUI程序，
GUI程序中内置了部分常用的例程，可以方便的选择AI功能进行体验。受限于K230图形渲染能力以及
GUI程序的复杂度，请仔细阅读该文档，以更好的理解与使用GUI程序
当前文档对应的GUI程序版本为【YAHBOOM K230 GUI 1.0】
你可以在GUI程序的【设置 / 我的设备 / 系统版本】处找到当前镜像对应的系统的版本
在拿到我们的K230后，我们可以直接通过type-c接口供电。
如果另一端要连接到电脑USB口，请使用USB3.0的口（一般接口内部是蓝色的），否则可能供电
达不到K230需要的5v
```

### 第2页

```
在空白区域（图中箭头指向的区域）左右滑动可以翻页
点击对应的图标，可以进入到对应的程序功能里面
```

### 第3页

```
1.0版本提供了【无线网络】、【声音】、【我的设备】、【显示】以及【语言 & Language】五个类
别，我们逐个讲解
在不使用大模型的情况下，建议先不要开启WIFI网络
在这个界面中，我们可以选择 开启/关闭WIFI网络
```

### 第4页

```
常见问题说明：
如遇到连接不上WIFI & 卡死，请检查 ：
1. WIFI密码输入的对不对
2. WIFI是否为2.4Ghz
3. WIFI芯片偶尔会出现链接异常，请尝试将 K230 断电 然后 等待 15秒 后再重新尝试连接
```

### 第5页

```
拖动音量调节进度条，可以改变系统音量
注1：当前版本的GUI程序中不存在需要播放声音的部分
注2：当前版本的滑动条在拖动的时候有不小的概率触发自动跳到0的情况，可以通过“点击”进度条
的位置代替“拖动”操作，这样触发自动跳到0的可能性会降低
在这个界面中，可以看到当前K230的一些基础信息，在此不详细讲述
```

### 第6页

```
调整亮度[当前版本暂不支持]和分辨率
注：此处的分辨率指的是摄像头通道3的捕获分辨率，一般情况下不需要修改
```


## FPIOA引脚分配

**页数:** 4

### 第1页

```
FPIOA 引脚分配
FPIOA 常用方法
YAHBOOM K230 引脚
K230 的引脚支持 FPIOA (Field Programmable Input and Output Array (现场可编程 IO 阵列))
FPIOA可以简单理解为，让K230上的某一个引脚，在硬件层面上复用为uart 、iic 、pwm等多种功能
FPIOA (也叫IOMUX) 主要配置物理PAD (管脚) 的功能，由于soc功能多管脚 (pads) 少，多个功能共享同
一个I / O管脚(pads), 但是一个pads同一时间只能使用其中一个功能,所以需要IOMUX进行功能选择。
注：本节内容以理论以及介绍FPIOA操作为主，在学习后面的实际章节时，我们才能更直接的体会
到FPIOA的实际的用法和作用
源码位于 [源码汇总/02.Basic/01.fpioa.py]
执行下述代码
from machine import FPIOA
# 实例化FPIOA
fpioa = FPIOA()
# 打印所有引脚配置
```

### 第2页

```
YAHBOOM K230
为压缩模块体积，我们的 K230 模块并没有将芯片支持的所有引脚都引出来。我们来看一下YAHBOOM
K230 常用的一些引脚
1. 散热片旁边的两排排针
1 ：GPIO 42，可复用为：GPIO42 / UART1_RTS / PWM0 / QSPI1_D2 / RESV /
2 ：GPIO 43，可复用为：GPIO43 / UART1_CTS / PWM1 / QSPI1_D3 / RESV /
3 ：GPIO 33，可复用为：GPIO33 / IIC0_SDA / IIS_WS / UART3_RXD / RESV /
```

### 第3页

```
4 ：GND
5 ：GPIO 32，可复用为：GPIO32 / IIC0_SCL / IIS_CLK / UART3_TXD / RESV /
6 ：GPIO 26，可复用为：GPIO26 / MMC1_CLK / RESV / PDM_CLK /
7 ：GND
8 ：GPIO 34，可复用为：GPIO34 / IIC1_SCL / IIS_D_IN0 / PDM_IN3 / UART3_RTS /
9 ：5v 输出
10 ：GPIO 35，可复用为：GPIO35 / IIC1_SDA / IIS_D_OUT0 / PDM_IN1 / UART3_CTS /
11 ：5v 输出
12 ：3.3v 输出
！！！在连接12pin GPIO时，请务必确认丝印标识确保正确连接。由短接、反接、超压或过
流造成的人为损坏，将无法提供售后维修服务。！！！！
2. USB 口旁边的 通讯接口
2 ：GND
3 ：UART1_TXD | 可复用为 GPIO9 / PWM4 / UART1_TXD / IIC1_SCL / RESV/
4 ：UART1_RXD | 可复用为 GPIO10 / CTRL_IN_3D / UART1_RXD / IIC1_SDA / RESV/
```


## RGB灯

**页数:** 5

### 第1页

```
WS2812 驱动
本节我们来学习如何使用代码控制 YAHBOOM K230上面的 RGB 灯
我们打开 CanMV IDE，将 K230 连接至电脑。
按 Ctrl + N 键新建一份代码，并删除所有自动生成的代码内容
```

### 第2页

```
复制下面的代码并粘贴到IDE中 [源码汇总/02.Basic/02.1_rgb.py]
# 导入YbRGB库 (Import YbRGB library)
from ybUtils.YbRGB import YbRGB
# 导入时间库 (Import time library)
import time
# 实例化YbRGB对象 (Initialize YbRGB object)
YbRGB = YbRGB()
# 让RGB灯显示蓝色 (82, 139, 255) (Make the RGB light display blue color (82, 139,
YbRGB.show_rgb((82, 139, 255))
# 程序阻塞等待3秒 (Block the program for 3 seconds)
time.sleep(3)
# 关闭RGB灯 (0,0,0) (Turn off the RGB light by setting color to (0,0,0))
YbRGB.show_rgb((0,0,0))
我们还可以结合time模块以及math模块，模拟实现一个更好看的呼吸灯效果
代码如下 [源码汇总/02.Basic/02.2_better_rgb.py]
```

### 第3页

```
def breath_effect(r, g, b, duration=2):
实现呼吸灯效果 (Implement breathing light effect)
r, g, b: 目标颜色的RGB值（0-255） (Target color RGB values (0-255))
duration: 一次呼吸效果的持续时间（秒） (Duration of one breathing cycle in
seconds)
steps = 1000 # 渐变步数 (Number of gradient steps)
for i in range(steps):
# 使用正弦函数使亮度变化更加平滑 (Use sine function to make brightness change
smoother)
brightness = math.sin(i / steps * math.pi)
current_r = int(r * brightness)
current_g = int(g * brightness)
current_b = int(b * brightness)
rgb.show_rgb([current_r, current_g, current_b])
time.sleep(duration / (2 * steps))
```

### 第4页

```
LED的控制信号连接到开发板的QSPI0_D0引脚（引脚16）
2. 颜色设置原理：
def set_led(self, index, r, g, b):
if 0 <= index < self._num_leds:
self._buf[index*3] = g # 注意顺序是GRB而不是RGB
self._buf[index*3 + 1] = r
self._buf[index*3 + 2] = b
每个LED需要3个字节数据，分别代表绿(G)、红(R)、蓝(B)
数值范围是0-255，值越大颜色越亮
3. 数据传输原理（show函数）：
WS2812B LED的通信协议比较特殊：
每个比特"1"用高电平110和低电平000表示
每个比特"0"用高电平100和低电平000表示
因此代码中：
# 表示二进制1
```

### 第5页

```
这是因为 WS2812B RGB LED 和电脑显示器在显示原理上有根本的区别：
显示器的工作原理 ：
显示器是发光二极管或液晶面板通过阻挡或透过背光来显示颜色
RGB(0,0,0) 表示所有颜色通道都不发光/完全阻挡背光，因此呈现黑色
RGB(255,255,255) 表示所有颜色通道全亮/完全透过背光，呈现白色
WS2812B LED的工作原理 ：
RGB LED 是通过向LED发送电信号来控制发光
RGB(0,0,0) 表示不发送任何信号，LED 处于"关闭"状态
RGB(255,255,255) 表示三个颜色通道都全功率发光，呈现白色
```


## 蜂鸣器

**页数:** 3

### 第1页

```
蜂鸣器的分类
本节我们来学习如何使用代码控制 YAHBOOM K230上面的 蜂鸣器
蜂鸣器是一种可以发出蜂鸣声音的电子元器件。
它通过电磁或压电原理产生声音, 常应用于各种电子设备中,常见于警报器、电子玩具、电子信号装
我们打开 CanMV IDE，将 K230 连接至电脑。
按 Ctrl + N 键新建一份代码，并删除所有自动生成的代码内容
复制下面的代码并粘贴到IDE中 [源码汇总 / 02.Basic / 03.1_buzzer.py]
# 导入蜂鸣器库 (Import buzzer library)
from ybUtils.YbBuzzer import YbBuzzer
# 导入时间库 (Import time library)
import time
# 创建蜂鸣器实例 (Create buzzer instance)
buzzer = YbBuzzer()
# 示例1：短鸣一声 (Example 1: Short beep)
buzzer.beep() # 使用默认参数发出蜂鸣声 (Make a beep with default parameters)
```

### 第2页

```
点击运行按钮，可以听到K230的蜂鸣器中发出了不同的声音
K230模块上的蜂鸣器是无源蜂鸣器，连接在 K230的一个PWM输出通道上。
PWM相关的内容我们会在后续教程中详细讲解
我们可以通过修改 PWM 输出值，来让蜂鸣器发出不同频率的声音
下面是用无源蜂鸣器模拟演奏音符的代码 [ 源码汇总 / 02.Basic / 03.2_twinkle_twinkle.py ]
# 导入蜂鸣器库 (Import buzzer library)
from ybUtils.YbBuzzer import YbBuzzer
# 导入时间库 (Import time library)
import time
# 创建蜂鸣器实例 (Create buzzer instance)
buzzer = YbBuzzer()
# 定义音符频率（Hz）(Define note frequencies in Hz)
C5 = 523 # 1 - 中央C (Middle C)
D5 = 587 # 2 - 中央D (Middle D)
E5 = 659 # 3 - 中央E (Middle E)
```

### 第3页

```
# 程序入口点 (Program entry point)
if __name__ == "__main__":
# 调用函数演奏旋律 (Call function to play the melody)
play_twinkle()
蜂鸣器的分类
上面我们提到了无源蜂鸣器，这里我们来简单介绍一下蜂鸣器的分类
从驱动方式来说，我们可以把蜂鸣器分为有源和无源两种
有源蜂鸣器（Active Buzzer） 是内部集成有振荡电路的蜂鸣器。它不需要外部驱动电路,只需要输入一
个直流电源就能直接发出声音。有源蜂鸣器结构相对简单,适合小型化设计,常见于电子玩具、报警器等对
体积和功耗有要求的场合。
无源蜂鸣器（Passive Buzzer）是不包含振荡电路的蜂鸣器,需要外部驱动电路提供交流信号才能工作。
适合大功率、大声音应用,如汽车喇叭、工业警报器等。外部驱动电路可以是单片机、专用驱动芯片等,根
据应用需求设计。
使用无源蜂鸣器的优点是可以通过调整外部信号的频率和占空比来实现更丰富的音调和音量控制。
```


## 按键

**页数:** 4

### 第1页

```
使用FPIOA功能
本节我们来学习如何使用K230模块上的用户按键
① 该按键为我们可以使用的自定义按键，这节教程将介绍如何读取该按键的状态
② 该按键为复位（RST）按键，按下后K230会进行重启
为了方便使用，我们将按键功能封装在ybUtils.YbKey这个库中
复制下面的代码到CanMV IDE中运行 [源码汇总 / 02.Basic / 04.key.py]
```

### 第2页

```
from ybUtils.YbKey import YbKey
import time
# 创建按键实例
# create key
key = YbKey()
# 持续监测按键状态
# Monitor key status
while True:
if key.is_pressed():
print("检测到按键按下", "pressed")
time.sleep_ms(100) # 延时以避免过于频繁的检测 (Delay to reduce detect frequence)
运行这段代码后，我们可以尝试按下K230上的自定义按键①，观察到串行终端会在我们按下的时候有提
注意不要按到RST键了。靠近USB线这一端的按键是RST复位键
使用FPIOA功能
下面是 YbKey 模块的原始代码
```

### 第3页

```
按键类，用于处理按键输入
(Key class for handling button inputs)
def __init__(self):
初始化按键对象
(Initialize the key object)
# 创建FPIOA对象，用于配置引脚功能
# (Create FPIOA object for configuring pin functions)
self._fpioa = FPIOA()
# 设置使用的引脚编号为61
# (Set the pin number to be used as 61)
self._pin_num = 61
# 配置引脚功能：
# - 将物理引脚映射到GPIO功能
# - ie=1：启用输入
# - oe=0：禁用输出
```

### 第4页

```
# (When the button is pressed, due to the pull-up configuration, the pin
value becomes 0)
return True if self._key.value()==0 else False
```


## 串口通信

**页数:** 7

### 第1页

```
打开串口助手
常见问题 & 补充
USB转TTL模块
关闭串口助手
本节我们介绍通过K230的串口与上位机进行通信
这里我们需要用到一个【USB转TTL模块】以及一根【PH2.0 4Pin转杜邦散头2.54(公转母,200mm)】
因为本节教程中，我们会使用电脑作为和K230通信的设备，而现代电脑通常只有USB接口，不直
接提供TTL串口，所以我们需要使用一个USB转TTL模块进行 “翻译”
```

### 第2页

```
打开串口助手
在配套资料的【0.开发板资料】中，双击运行 UartAssist.exe 串口助手
打开之后，我们在①处选择USB转TTL模块在电脑中显示的串口号
一般情况下这个串口号会以CH340结尾
最快速的判断方法是通过拔出USB转TTL和插上之后进行对比，拔出后消失的串口号就是USB转
TTL的串口
```

### 第3页

```
我们打开 CanMV IDE，将 K230 连接至电脑。
按 Ctrl + N 键新建一份代码，并删除所有自动生成的代码内容
复制下面的代码并粘贴到IDE中 [ 源码汇总 / 02.Basic / 05.uart.py ]
# 导入串口通信库
# (Import Yahboom UART communication library)
from ybUtils.YbUart import YbUart
```

### 第4页

```
# 创建串口实例，设置波特率为115200
# (Create UART instance with baud rate set to 115200)
# 波特率是指每秒传输的比特数，115200是常用的高速通信速率
# (Baud rate refers to bits per second, 115200 is a commonly used high-speed
communication rate)
uart = YbUart(baudrate=115200)
# 发送数据到连接的设备
# (Send data to the connected device)
# 发送字符串"Hello Yahboom"并附加换行符
# (Send the string "Hello Yahboom" with a newline character)
uart.send("Hello Yahboom\n")
# 无限循环，持续监听串口数据
# (Infinite loop to continuously monitor serial port data)
while True:
# 读取串口接收到的数据
```

### 第5页

```
对应代码中的
uart.send("Hello Yahboom\n")
然后我们尝试用串口助手向K230发送信息
观察到CanMV IDE的串行终端中有如下输出
```

### 第6页

```
这里有几个常见的问题：
1. 为什么字符串是一个 b'xxxxxxxxxx （发送的内容）'的格式 ？
答：接收到的信息默认是bytes的数据类型。可以使用.decode方法转为字符串
注意，这里暂时不能接收中文字符
2. 为什么逗号"，"变成了 "\xef\xbc\x8c" ?
答：因为发送的时候使用的是中文的逗号，中文字符的bytes形式就是这样的。
*更新：read方法中，设置decode=True可以正常解析大部分的中文字符了
3. 为什么分为了两行？
因为默认的接受缓冲区大小为128字节，超出缓冲区大小的就会作为新的一次接收
缓冲区大小可以修改
常见问题 补充
USB TTL
为什么 K230 和 电脑通信需要USB转TTL模块？
1. 接口差异：K230的通信几口使用TTL（晶体管-晶体管逻辑）串口通信，而现代电脑通常只有USB接
口，不直接提供TTL串口。
```


## I2C通讯

**页数:** 7

### 第1页

```
I2C 通讯
I2C 通讯
驱动OLED
SSD1306
UART 和 IIC
本节教程中，我们将学习如何使用K230的 I2C 接口进行通信
我们会用K230的IIC1，点亮一块128*32的OLED屏幕作为IIC的使用示例
什么是IIC (I2C， I²C) ?
和前一节我们学过的UART一样，IIC（I²C）也是一种串行通信协议。这节教程的最后我们会简单了
解一下这两种通信协议的区别
我们按照如图所示的方法接线：
```

### 第2页

```
实拍图如下：
```

### 第3页

```
驱动OLED
将下面的代码复制到CanMV IDE中并运行
# 导入 machine 模块中的 I2C 和 FPIOA 类
# (Import the I2C and FPIOA classes from the machine module)
from machine import I2C
from machine import FPIOA
# 导入 ssd1306 模块中的 SSD1306_I2C 类
# (Import the SSD1306_I2C class from the ssd1306 module)
from ybUtils.ssd1306 import SSD1306_I2C
# 导入时间模块
# (Import the time module)
import time
```

### 第4页

```
# 实例化 FPIOA 对象
# (Create an instance of the FPIOA object)
fpioa = FPIOA()
# 创建 I2C 实例，使用 I2C 通道 1
# (Create an I2C instance, using I2C channel 1)
i2c = I2C(1)
# 配置引脚功能:
# - 将 GPIO 引脚 34 映射到 I2C1_SCL 功能
# - 将 GPIO 引脚 35 映射到 I2C1_SDA 功能
# (Configure pin functions:
# - Map GPIO pin 34 to I2C1_SCL function
# - Map GPIO pin 35 to I2C1_SDA function)
fpioa.set_function(34, FPIOA.IIC1_SCL, oe=1, ie=1, pu=1, st=1, ds=15)
fpioa.set_function(35, FPIOA.IIC1_SDA, oe=1, ie=1, pu=1, st=1, ds=15)
# 创建 SSD1306 OLED 显示器实例
```

### 第5页

```
代码执行的流程图如下：
```


## PWM

**页数:** 3

### 第1页

```
输出PWM信号
本节教程中，我们将学习如何使用K230的GPIO接口输出PWM信号
什么是PWM信号 ?
PWM（Pulse-width modulation）是脉冲宽度调制的缩写。脉冲宽度调制是一种模拟信号电平
数字编码方法。脉冲宽度调制PWM是通过将有效的电信号分散成离散形式从而来降低电信号所传
递的平均功率的一种方式。所以根据面积等效法则，可以通过对改变脉冲的时间宽度，来等效的获
得所需要合成的相应幅值和频率的波形。PWM信号是通过调节占空比的变化来调节信号、能量等
由于PWM信号无法直观看到，需要借助示波器来查看，请自备示波器。
将示波器的通道1连接IO42，通道2连接IO43，GND接地。
```

### 第2页

```
输出PWM信号
将下面的代码复制到CanMV IDE中并运行
from machine import PWM
import time
# 实例化PWM通道0，频率为1000Hz，占空比为50%，默认使能输出
# Instantiate PWM channel 0 with a frequency of 1000Hz, a duty cycle of 50%, and
enable the output by default
pwm0 = PWM(42,freq=1000,duty=50)
# 实例化PWM通道1，频率为1000Hz，占空比为50%，默认使能输出
# Instantiate PWM channel 1 with a frequency of 1000Hz, a duty cycle of 50%, and
enable the output by default
pwm1 = PWM(43,freq=1000,duty=50)
pwm1.duty(0)
# 调整通道1频率为1000Hz
# Adjust the frequency of Channel 1 to 1000Hz
```

### 第3页

```
# Adjust the duty cycle of Channel 1 to 80%
pwm1.duty(80)
# 阻止程序退出
# Prevent the program from exiting
while True:
time.sleep(1)
然后观察示波器上的电平信号。如下图所示：
```


## WDT看门狗

**页数:** 5

### 第1页

```
看门狗(WDT)
看门狗(WDT)
例程实验效果简介
1.什么是看门狗？
2.看门狗的工作原理
3. 主要用途
例程代码流程图
例程实验效果简介
1.什么是看门狗？
看门狗(Watchdog Timer)是嵌入式系统中的一种硬件定时器，主要用于系统的自我检测和恢复。它就像
一个"监督者"，通过定时器持续监控系统运行状态，当系统出现异常时可以自动触发系统复位。
2.看门狗的工作原理
看门狗的工作原理包含以下几个关键环节：
初始化：设置看门狗并指定超时时间
运行监控："喂狗"操作定期重置计时器
```

### 第2页

```
("fed") within a specified time. It's mainly used for detecting and recovering
from system failures.
def init_watchdog(id=1, timeout=3):
"""初始化看门狗 | Initialize watchdog
id: 看门狗ID | Watchdog ID
timeout: 超时时间(秒) | Timeout period(seconds)
Returns:
WDT对象 | WDT object
详细解析 | Analysis:
创建WDT对象，设置超时时间。如果超过timeout秒没有喂狗，系统将重启。
Creates WDT object and sets timeout. System will restart if not fed within
timeout seconds.
return WDT(id, timeout)
except Exception as e:
print(f"看门狗初始化失败 | Watchdog initialization failed: {e}")
```

### 第3页

```
2. Perform periodic feeding
3. Stop feeding and wait for system restart
# 初始化看门狗 | Initialize watchdog
wdt = init_watchdog()
if not wdt:
return
# 喂狗循环 | Feeding loop
feed_watchdog(wdt)
# 等待重启 | Wait for restart
print("停止喂狗，等待系统重启... | Stop feeding, waiting for system restart...")
while True:
time.sleep(0.1) # 降低CPU占用 | Reduce CPU usage
if __name__ == '__main__':
main()
例程代码流程图
```


## 定时器

**页数:** 5

### 第1页

```
例程实验效果简介
例程实验效果简介
本节我们来学习使用K230的定时器
K230 内部包含 6 个 Timer 硬件模块，最小定时周期为 1 微秒。通过这些定时器，可以实现精确的定时
和周期性任务。
本节中，我们分别设定一个单次定时器和一个周期定时器，
单次定时器只会触发一次回调函数
而周期定时器则会在程序进行的过程中，按照设定的周期时长不断地执行回调函数
我们运行这节的例程代码，可以看到控制台输出如下内容：
代码文件位于：【源码汇总 / 02.Basic / 09.timer.py】
from machine import Timer
import time
def timer_callback_once(t):
单次定时器回调函数
One-shot timer callback function
```

### 第2页

```
Periodic timer callback function
print("周期定时器触发了！ Periodic timer triggered!")
# 实例化一个软定时器
# Initialize a virtual timer
timer = Timer(-1)
# 配置单次模式定时器，周期为100ms
# Configure one-shot timer with 100ms period
print("启动单次定时器 Starting one-shot timer...")
timer.init(period=100,
mode=Timer.ONE_SHOT,
callback=timer_callback_once)
# 等待单次定时器触发完成
# Wait for one-shot timer to complete
time.sleep(0.2)
# 配置周期模式定时器，频率为1Hz（周期1秒）
```

### 第3页

```
完整流程图如下：
```


## FFT傅里叶变换

**页数:** 4

### 第1页

```
什么是傅里叶变换？
FFT（快速傅里叶变换）模块可以对输入数据进行傅里叶变换，并返回相应的频率幅值。通过 FFT 运
算，时域信号可以转换为频域信号，有助于分析信号的频率成分
什么是傅里叶变换？
傅里叶变换是一种将时域信号转换为频域信号的数学工具。简单来说,它可以将任何周期性的信号分解成
若干个不同频率的正弦波的叠加。
常见应用领域:
1. 信号处理
音频压缩(MP3等格式)
图像压缩(JPEG等格式)
2. 通信系统
3. 物理和工程
量子力学计算
4. 医学成像
核磁共振(MRI)
```

### 第2页

```
from ulab import numpy as np
傅里叶变换(Fourier Transform)是一种将时域信号分解为不同频率正弦波的叠加的数学方法。
它可以帮助我们分析信号中包含的频率成分。FFT(快速傅里叶变换)是一种高效计算傅里叶变换的算法。
The Fourier Transform is a mathematical method that decomposes a time-domain
signal into
the sum of sinusoidal waves of different frequencies. It helps us analyze the
frequency
components contained in a signal. FFT (Fast Fourier Transform) is an efficient
algorithm
for computing the Fourier transform.
# 定义圆周率常量
# Define PI constant
PI = 3.14159265358979323846264338327950288419716939937510
class SignalProcessor:
def __init__(self, num_points=64):
```

### 第3页

```
# Convert list to numpy array
data_array = np.array(self.data, dtype=np.uint16)
# 创建FFT对象并执行变换
# Create FFT object and perform transform
fft_obj = FFT(data_array, self.num_points, 0x555)
# 获取FFT结果
# Get FFT results
fft_result = fft_obj.run()
# 计算幅值谱
# Calculate amplitude spectrum
amplitude_spectrum = fft_obj.amplitude(fft_result)
# 计算频率点
# Calculate frequency points
frequency_points = fft_obj.freq(self.num_points, sampling_rate)
return {
```


## SHA256加密

**页数:** 4

### 第1页

```
SHA256 加密
SHA256 加密
SHA256 的特点
代码要点说明
SHA256 是密码学中常用的哈希算法，属于 SHA-2（Secure Hash Algorithm 2）家族。它能将任意长度
的输入数据转换成固定长度（256位/32字节）的输出，这个输出通常以64位十六进制数表示。
SHA256 的特点
单向性：从输出很难推导出输入
确定性：相同输入总是产生相同输出
雪崩效应：输入的微小变化会导致输出的显著不同
抗碰撞性：找到两个不同输入产生相同输出非常困难
固定长度输出：256位（32字节）
1. 数字签名
2. 数据完整性验证
3. 密码存储
```

### 第2页

```
完整版的代码位于 [ 源码汇总 / 02.Basic / 11.sha256.py ]
# 导入 hashlib 模块，用于提供 SHA-256 哈希功能
# (Import the hashlib module for SHA-256 hashing functionality)
import hashlib
# 创建一个包含65个零字节的字节数组
# (Create a byte array containing 65 zero bytes)
```

### 第3页

```
a = bytes([0] * 65)
# 创建一个 SHA-256 哈希对象
# (Create a SHA-256 hash object)
b = hashlib.sha256()
# 更新哈希对象，使用字节数组 a 进行两次更新
# (Update the hash object with the byte array a twice)
b.update(a)
b.update(a)
# 获取最终的哈希值
# (Get the final hash value)
c = b.digest()
# 打印哈希值
# (Print the hash value)
print(c)
# 检查哈希值是否与预期值相同
```

### 第4页

```
代码要点说明
1. 创建哈希对象的两种方式：
先创建空对象，然后用 update() 方法添加数据
创建对象时直接传入数据
2. 增量哈希：
代码中第一部分展示了 update() 方法的使用，可以多次调用来添加数据
这相当于计算连接在一起的数据的哈希值 (即 130 个零字节)
3. 哈希结果获取：
digest() 方法返回二进制格式的哈希值
也可以使用 hexdigest() 获取十六进制字符串表示
4. 哈希验证：
代码通过比较生成的哈希值与预期值来确保算法实现正确
展示了SHA256算法的确定性特性（相同输入总是产生相同输出）
5. 输入大小与哈希值：
无论输入数据大小如何（65个字节、130个字节或1024个字节），输出始终是32字节
```


## AES加密

**页数:** 3

### 第1页

```
AES 加密
AES 加密
什么是 AES？
AES 的基本特点
AES 的工作模式
1. 导入模块
2. AES-128 ECB 模式测试
3. 无效密钥长度测试
4. 数据长度不对齐测试
AES 的重要概念解释
1. 密钥长度
2. ECB 模式的局限性
3. 填充问题
本节内容较为复杂，需要有一定的理论基础。跳过这节不会影响学习后续的内容
本节源码位于 [ 源码汇总 / 02.Basic / 12.aes.py ]
```

### 第2页

```
1. 导入模块
import ucryptolib
这里导入了 MicroPython 中的加密库 ucryptolib，它是专为资源受限设备设计的轻量级加密库。
2. AES-128 ECB 模式测试
key = b'1234567890abcdef' # 16 字节的密钥
plaintext = b'This is 16 bytes' # 16 字节的明文
这里定义了：
密钥 (key)：长度为 16 字节，对应 AES-128
明文 (plaintext)：要加密的数据，正好是 16 字节
cipher = ucryptolib.aes(key, ucryptolib.MODE_ECB)
encrypted = cipher.encrypt(plaintext)
这两行代码：
1. 创建一个 AES 加密器对象，使用 ECB 模式
2. 对明文进行加密，得到密文
cipher = ucryptolib.aes(key, ucryptolib.MODE_ECB)
```

### 第3页

```
4. 数据长度不对齐测试
cipher = ucryptolib.aes(key, ucryptolib.MODE_ECB)
cipher.encrypt(b'short')
assert False, "Unaligned data not detected"
except ValueError:
print("Passed")
这段代码测试了数据长度不是 16 字节倍数的情况。在 ECB 模式下，数据长度必须是 16 字节的倍数，
这里使用了一个只有 5 字节的数据，预期会抛出 ValueError 异常。
AES 的重要概念解释
1. 密钥长度
AES-128：使用 16 字节（128 位）密钥
AES-192：使用 24 字节（192 位）密钥
AES-256：使用 32 字节（256 位）密钥
密钥越长，安全性越高，但性能可能略有下降。
2. ECB 模式的局限性
```


## 多线程

**页数:** 3

### 第1页

```
例程实验效果简介
多线程模块 (_thread)
LockType
allocate_lock()
exit()
get_ident()
stack_size([size])
start_new_thread(function, args)
例程实验效果简介
本节例程代码位于：【源码汇总 / 02.Basic / 13.thread.py】
我们用CanMV IDE打开例程代码，将K230用usb连接到电脑上
点击CanMV IDE左下角的运行按钮，同时打开下面的串行终端
可以看到串行终端里面会交替循环输出
This is thread THREAD_1
This is thread THREAD_2
```

### 第2页

```
# 定义线程执行的函数 Define the function to be executed in threads
# name: 线程名称参数 Thread name parameter
def func(name):
while True:
# 每隔一秒输出一次信息 Print message every second
print("This is thread {}".format(name))
# 休眠1秒 Sleep for 1 second
time.sleep(1)
# 创建并启动第一个线程 Create and start the first thread
# func: 线程函数 Thread function
# ("THREAD_1",): 传递给线程函数的参数(必须是元组格式)
# Arguments passed to thread function (must be tuple format)
_thread.start_new_thread(func,("THREAD_1",))
# 延时500毫秒
# Delay 500ms to give the first thread a chance to start
```

### 第3页

```
1. _thread 模块的多线程实现的是系统级别的多线程
这意味着程序从硬件的角度上来看其实还是单线程进行的，只是Micropython通过内部的线
模拟的实现多线程的效果。
2. _thread 模块的线程调度机制是非抢占式的
这意味着你必须手动的去避免某一个线程一直占用处理器资源，通常的做法是在每个线程
（如果有循环的话）
在循环的结尾处添加一个主动的延迟函数time.sleep_us(1)。只有当执行到sleep的时候，系
统才会进行一次线程的调度
3. python的_thread模块经过了多次的更新，在3.8以前都未被正式的确定使用，
K230固件中的Micropython对_thread的使用方法并不一定完全符合最新版python中的文档
LockType
线程锁类型，用于线程同步。
acquire(): 获取锁。如果锁已被其他线程持有，将阻塞直到锁被释放。
locked(): 返回锁的状态。如果锁被某个线程持有返回 True，否则返回 False。
release(): 释放锁。只能由持有锁的线程调用。
```


## 文件读写

**页数:** 4

### 第1页

```
例程实验效果简介
关于文件读写操作
例程实验效果简介
我们经常会遇到需要将数据断电保存的情况，比如将传感器获取到的数据以文件的形式存储下来，
方便后续对数据的进一步操作。其实不管是在代码中用import导入模块，还是后面我们会学习到
的 “拍照保存图片”、“读取模型文件”
这些行为的底层都依赖于文件系统的读写操作。在本节教程中，我们将介绍一种比较常用的文件读
本节例程代码位于：【源码汇总 / 02.Basic / 14.file.py】
我们用CanMV IDE打开例程代码，将K230用usb线连接到电脑上
在系统的文件管理器中，打开CanMV对应的目录。我们进入 CanMV/sdcard这个目录里面
CanMV/sdcard/ 目录对应在代码里面就是 /sdcard/
点击CanMV IDE左下角的运行按钮，同时打开下面的串行终端，可以看到这里输出了Hello Yahboom
```

### 第2页

```
等待程序运行结束后，我们再回到文件管理器里面，可以看到这里多出来了一个yahboom.txt文件
我们双击打开这个文件，里面的内容是“Hello Yahboom”
```

### 第3页

```
# 文件写入
with open('/sdcard/yahboom.txt', 'w') as f:
f.write("Hello Yahboom")
# 文件读取
with open('/sdcard/yahboom.txt', 'r') as f:
print(f.read())
我们使用with open as 语法来打开文件系统中的文件
open()方法有两个参数，第一个参数是文件路径，第二个参数是打开模式，
常用的有 r (read，读取模式) 和 w (write, 写入模式)
with open as .... 是一种更为推荐的文件操作方法
1. with open as 会自动关闭文件，无论代码是否发生异常。退出 with 代码块时，Python 会
自动调用文件对象的 close() 方法。
2. 直接使用 open() 需要手动调用 close() 来关闭文件。如果忘记关闭或代码抛出异常，可
能会造成资源泄露。
我们可以看一下用与不用的区别
```

### 第4页

```
# 读取模式打开
f = open('test.txt', 'r')
# 写入模式打开
f = open('test.txt', 'w')
# 追加模式打开
f = open('test.txt', 'a')
# 二进制模式
f = open('test.txt', 'rb')
2. 基本读写操作
# 读取操作
f = open('test.txt', 'r')
content = f.read() # 读取全部内容
line = f.readline() # 读取一行
lines = f.readlines() # 读取所有行到列表
f.close()
```


## 图像显示

**页数:** 5

### 第1页

```
例程实验效果简介
Image 模块
例程实验效果简介
例程代码位于：【源码汇总 / 02.Basic / 15.Image.py】
我们用CanMV IDE打开例程代码，将K230用USB线连接到电脑上
本节教程需要准备一张PNG格式的图片
按照手册描述jpeg格式的图片也可以，但实际测试发现效果没有PNG格式的图片好，所以我们可以先把
想要显示的图片转换为PNG
这里我已经准备好了一张图片，路径如下【/sdcard/resources/wp.png】
我们打开例程代码，点击左下角的运行按钮，可以看到屏幕上（和帧缓冲区里）会显示出我们准备好的
*注：图片的尺寸不能超过Display显示设备的尺寸限制，如果使用配套屏幕，则分辨率要限制在
640x480
```

### 第2页

```
*位深为8的PNG图像无法正常加载，IDE会报错：RuntimeError: given output image colortype
or bitdepth not supported for color conversion
可以使用我们资料里提供的PNG位深转换器来转换图片的位深为24或32
显示图片的流程：
```

### 第3页

```
显示图像的代码如下：
本节例程需要用到Media的display和media模块，后续和多媒体相关的操作都需要引入这两个模块
除此之外还要引入image模块用于处理图片信息
from media.display import *
from media.media import *
import image,time
Display.init(Display.ST7701, width = 640, height = 480, osd_num = 1, to_ide =
# 如果没有选配屏幕，则使用这一条初始化代码：
# Display.init(Display.VIRT, width = 1920, height = 1080)
img=image.Image("/sdcard/resources/wp.png", copy_to_fb=True)
MediaManager.init()
# 这里必须将png图片转换为rgb888或rgb565，否则无法显示
img = img.to_rgb888()
Display.show_image(img)
while True:
```

### 第4页

```
Image 类是机器视觉处理中的基础对象。此类支持从 Micropython GC、MMZ、系统堆、VB 区域等内
存区域创建图像对象。此外，还可以通过引用外部内存直接创建图像（ALLOC_REF）。未使用的图像对
象会在垃圾回收时自动释放，也可以手动释放内存。
支持的图像格式如下：
BINARY
GRAYSCALE
RGB565
YUV422
ARGB8888（新增）
RGB888（新增）
RGBP888（新增）
YUV420（新增）
支持的内存分配区域：
ALLOC_MPGC：Micropython 管理的内存
ALLOC_HEAP：系统堆内存
```

### 第5页

```
# 在 MMZ 区域创建 ARGB8888 格式的 640x480 图像
img = image.Image(640, 480, image.ARGB8888)
# 在 VB 区域创建 YUV420 格式的 640x480 图像
img = image.Image(640, 480, image.YUV420, alloc=image.ALLOC_VB, phyaddr=xxx,
virtaddr=xxx, poolid=xxx)
# 使用外部引用创建 RGB888 格式的 640x480 图像
img = image.Image(640, 480, image.RGB888, alloc=image.ALLOC_REF,
data=buffer_obj)
手动释放图像内存：
del img
gc.collect()
更多关于Image模块的相关代码，可以参考嘉楠官方的API手册【https://www.kendryte.com/k230_can
mv/main/zh/api/openmv/image.html】
```


## 触摸显示

**页数:** 9

### 第1页

```
例程实验效果简介
TOUCH 相关文档
2. API 介绍
read 方法
deinit 方法
3. TOUCH_INFO 类
4.1 触摸事件
4.2 坐标旋转
4.3 触摸类型
例程实验效果简介
本节我们演示K230触摸屏的使用，需要选配屏幕
例程代码位于 【源码汇总 / 02.Basic / 16.touch.py】
我们用CanMV IDE打开例程代码，将K230用USB连接到电脑上
点击左下角运行按钮即可开始运行程序
初始界面是白色的
```

### 第2页

```
# 在引脚0上初始化触摸传感器
tp = TOUCH(0)
# Define display resolution constants
# 定义显示分辨率常量
DISPLAY_WIDTH = 640
DISPLAY_HEIGHT = 480
def display_test():
Function to test display and touch functionality
测试显示和触摸功能的函数
print("display and touch test")
# Create main background image with white color
# 创建白色背景的主图像
img = image.Image(DISPLAY_WIDTH, DISPLAY_HEIGHT, image.ARGB8888)
img.clear()
img.draw_rectangle(0, 0, DISPLAY_WIDTH, DISPLAY_HEIGHT,color=
```

### 第3页

```
img2.draw_line(last_x,last_y,pt.x, pt.y, color=(0,0,0),
thickness = 5)
Display.show_image(img2, layer = Display.LAYER_OSD2,
alpha = 128)
last_x = pt.x
last_y = pt.y
# Update display with background image
# 更新显示背景图像
Display.show_image(img)
time.sleep(0.05)
except KeyboardInterrupt as e:
print("user stop: ", e)
except BaseException as e:
print(f"Exception {e}")
# Cleanup and deinitialize display
```

### 第4页

```
处理其他异常
4. 清理工作:
启用休眠模式
释放媒体缓冲区
完整流程图如下：
```

### 第6页

```
以下内容选自CanMV K230 TOUCH API
2.16 TOUCH 模块 API 手册 — CanMV K230
```


## 摄像头显示

**页数:** 10

### 第1页

```
例程实验效果简介
摄像头相关API
2.1 sensor.reset
2.2 sensor.set_framesize
2.3 sensor.set_pixformat
2.4 sensor.set_hmirror
2.5 sensor.set_vflip
2.6 sensor.run
2.7 sensor.stop
2.8 sensor.snapshot
例程实验效果简介
这一节我们来调用一下摄像头，在IDE的帧缓冲区中显示摄像头捕获到的图像
我们用CanMV IDE打开例程代码，将K230用usb连接到电脑上
点击CanMV IDE左下角的运行按钮，可以看到IDE右上角的帧缓冲区中显示了摄像头捕获到的图像
本节教程的源码文件位于 [源码汇总 / 02.Basic / 17.sensor.py ]
```

### 第2页

```
# (Import media-related modules: sensor, display, media manager)
from media.sensor import *
from media.display import *
from media.media import *
# 定义图像宽度和高度常量
# (Define image width and height constants)
WIDTH = 640
HEIGHT = 480
# 初始化传感器变量为空
# (Initialize sensor variable as None)
sensor = None
# 使用默认配置构造传感器对象，设置指定宽度和高度
# (Construct a Sensor object with default configuration, setting specified
width and height)
sensor = Sensor(width = WIDTH, height = HEIGHT, fps=30)
```

### 第3页

```
while True:
# 帧率计时器tick
# (Tick the FPS timer)
fps.tick()
# 检查是否应该退出程序
# (Check if the program should exit)
os.exitpoint()
# 从传感器获取一帧图像
# (Capture a frame from the sensor)
img = sensor.snapshot()
# 在屏幕上显示结果图像
# (Display the resulting image on screen)
Display.show_image(img)
# 执行垃圾回收
# (Perform garbage collection)
```

### 第4页

```
以下内容节选自 CanMV Sensor API 章节
CanMV K230 平台的 sensor 模块负责图像采集与数据处理。该模块提供了一套高级 API，开发者可以
利用这些接口轻松获取不同格式与尺寸的图像，而无需了解底层硬件的具体实现。
sensor 0、sensor 1 和 sensor 2 分别代表三个图像输入传感器设备；Camera Device 0、Camera
Device 1 和 Camera Device 2 对应相应的图像处理单元；output channel 0、output channel 1 和
output channel 2 表示每个图像处理单元最多支持三个输出通道。通过软件配置，不同的传感器设备可
以灵活映射到相应的图像处理单元。
CanMV K230 的 sensor 模块最多支持三路图像传感器的同时接入，每一路均可独立完成图像数据的采
集、捕获和处理。此外，每个视频通道可并行输出三路图像数据供后端模块进行进一步处理。实际应用
中，具体支持的传感器数量、输入分辨率和输出通道数将受限于开发板的硬件配置和内存大小，因此需
根据项目需求进行综合评估。
通过 csi id 和图像传感器类型构建 Sensor 对象。
在图像处理应用中，用户通常需要首先创建一个 Sensor 对象。CanMV K230 软件可以自动检测内置的
图像传感器，无需用户手动指定具体型号，只需设置传感器的最大输出分辨率和帧率。有关支持的图像
传感器信息，请参见图像传感器支持列表。如果设定的分辨率或帧率与当前传感器的默认配置不符，系
```

### 第5页

```
参数 输入/
csi 端口，支持 0-2，具体端口请参考 可选，不同型号开发板的默
硬件原理图 认值不同
width sensor 最大输出图像宽度 输入 可选，默认 1920
height sensor 最大输出图像高度 输入 可选，默认 1080
fps sensor 最大输出图像帧率 输入 可选，默认 30
返回值 描述
Sensor 对象 传感器对象
sensor = Sensor(id=0)
sensor = Sensor(id=0, width=1280, height=720, fps=60)
sensor = Sensor(id=0, width=640, height=480)
2.1 sensor.reset
复位 sensor 对象。在构造 Sensor 对象后，必须调用此函数以继续执行其他操作。
sensor.reset()
参数名称 描述 输入/输出
```

### 第6页

```
# 初始化 sensor 设备 0 以及传感器 OV5647
sensor.reset()
2.2 sensor.set_framesize
设置指定通道的输出图像尺寸。用户可以通过 framesize 参数或直接指定 width 和 height 来配置
输出图像尺寸。宽度会自动对齐到 16 像素宽。
sensor.set_framesize(framesize=FRAME_SIZE_INVALID, chn=CAM_CHN_ID_0, alignment=0,
**kwargs)
参数名称 描述 输入/输出
framesize sensor 输出图像尺寸 输入
chn sensor 输出通道号 输入
width 输出图像宽度，kw_arg 输入
height 输出图像高度，kw_arg 输入
返回值 描述
输出图像尺寸不得超过图像传感器的实际输出能力。
各通道的最大输出图像尺寸受硬件限制。
```


## 摄像头图像翻转

**页数:** 7

### 第1页

```
摄像头图像翻转
摄像头图像翻转
摄像头水平镜像（翻转）
摄像头垂直翻转
API 描述
未翻转前的摄像头捕获到的图像如图所示：
摄像头水平镜像（翻转）
sensor.set_hmirror
配置图像传感器是否进行水平镜像。
sensor.set_hmirror(enable)
```

### 第2页

```
参数名称 描述 输入/输出
enable True 开启水平镜像功能 False 关闭水平镜像功能 输入
返回值 描述
sensor.set_hmirror(True)
代码位于 [源码汇总 / 02.Basic /18.1_sensor_hmirror.py]
Camera preview demo
摄像头预览演示
This script initializes camera sensor, displays preview and handles cleanup
本脚本初始化摄像头传感器、显示预览并处理清理工作
import sys
import uos as os
import time
from media.sensor import *
from media.display import *
from media.media import *
```

### 第3页

```
def main():
Main function to run camera preview
运行摄像头预览的主函数
sensor = None
# Initialize camera sensor
# 初始化摄像头传感器
sensor = init_sensor()
# Initialize virtual display with 640x480 resolution
# 初始化640x480分辨率的虚拟显示
Display.init(Display.VIRT, width=640, height=480, to_ide=True)
# Initialize media management
# 初始化媒体管理
MediaManager.init()
# Start sensor operation
# 启动传感器运行
```

### 第4页

```
# Enable sleep mode
# 启用睡眠模式
os.exitpoint(os.EXITPOINT_ENABLE_SLEEP)
time.sleep_ms(100)
# Release media resources
# 释放媒体资源
MediaManager.deinit()
if __name__ == "__main__":
main()
例程执行效果：
摄像头垂直翻转
API 描述
sensor.set_vflip
配置图像传感器是否进行垂直翻转。
sensor.set_vflip(enable)
```

### 第5页

```
返回值 描述
sensor.set_vflip(True)
代码位于 [源码汇总 / 02.Basic /18.2_sensor_vflip.py]
Camera preview demo
摄像头预览演示
This script initializes camera sensor, displays preview and handles cleanup
本脚本初始化摄像头传感器、显示预览并处理清理工作
import sys
import uos as os
import time
from media.sensor import *
from media.display import *
from media.media import *
def init_sensor():
Initialize camera sensor with specified configuration
```

### 第6页

```
运行摄像头预览的主函数
sensor = None
# Initialize camera sensor
# 初始化摄像头传感器
sensor = init_sensor()
# Initialize virtual display with 640x480 resolution
# 初始化640x480分辨率的虚拟显示
Display.init(Display.VIRT, width=640, height=480, to_ide=True)
# Initialize media management
# 初始化媒体管理
MediaManager.init()
# Start sensor operation
# 启动传感器运行
sensor.run()
# Main loop to capture and display frames
```


## 照相机

**页数:** 5

### 第1页

```
例程实验效果简介
例程实验效果简介
在后续训练自己的AI视觉模型的时候，建议用K230拍摄待识别的目标，保存图片作为训练集。
这样可以优化减少一些由于训练的照片与实际识别的环境不同而造成的效果欠佳
本节例程代码位于：[ 源码汇总 / 02.Basic / 19.snapshot.py ]
我们用CanMV IDE打开例程代码，将K230用USB连接到电脑上
在系统的文件管理器中，打开CanMV对应的目录。我们进入 CanMV/sdcard这个目录里面
拍照保存的图片路径在 [/sdcard/snapshot/] 目录下
运行程序，摄像头会被唤起，屏幕上显示当前正在拍摄的照片是第几张照片
按下Key键，K230会拍下当前的画面，并保存在【/sdcard/snapshot/（xxx）】目录下，每次运行保存
的文件夹 (xxx) 都会显示在屏幕上
以上图的代码为例，本次拍摄的照片保存路径为 [/sdcard/snapshot/28549/]
```

### 第2页

```
本节例程代码如下
# 导入必要的系统和操作系统模块
# Import necessary system and OS modules
import uos
import time
from media.sensor import *
from media.display import *
from media.media import *
import ybUtils.YbKey as YbKey
# 定义图片保存路径和文件命名相关变量
# Define variables for image saving path and file naming
save_path = "/data/snapshot/" # 保存基础路径 Base saving path
prefix = time.ticks_us() % 10000 # 使用时间戳作为文件夹名 Use timestamp as folder
i = 1 # 照片计数器 Photo counter
# 保存图像原始数据，可使用7yuv预览
```

### 第3页

```
# 尝试获取目录状态，如果目录存在就直接返回
# (Try to get directory status, if directory exists then return
directly)
os.stat(directory)
print(f'目录已存在: {directory}')
# (Directory already exists: {directory})
return
except OSError:
# 目录不存在，需要创建
# (Directory does not exist, need to create)
# 分割路径以获取父目录
# (Split path to get parent directory)
if '/' in directory:
parent = directory[:directory.rindex('/')]
if parent and parent != directory: # 避免无限递归
```

### 第4页

```
# Set channel 1 output format
sensor.set_framesize(width = 640, height = 480, chn = CAM_CHN_ID_1)
sensor.set_pixformat(Sensor.RGB565, chn = CAM_CHN_ID_1)
Display.init(Display.ST7701,width=640,height=480,to_ide = True)
# 初始化媒体管理器
# Initialize media manager
MediaManager.init()
# 启动传感器
# Start sensor
sensor.run()
last_status = False
while True:
# 捕获图像
# Capture image
img = sensor.snapshot(chn = CAM_CHN_ID_1)
```

### 第5页

```
# Stop sensor
if isinstance(sensor, Sensor):
sensor.stop()
# 反初始化显示
# Deinitialize display
Display.deinit()
os.exitpoint(os.EXITPOINT_ENABLE_SLEEP)
time.sleep_ms(100)
# 释放媒体缓冲
# Release media buffer
MediaManager.deinit()
具体工作流程：
1. 初始化设置：
设定照片保存路径为"/data/snapshot/"
用当前时间戳创建独特的文件夹名
```


## 绘制线条

**页数:** 4

### 第1页

```
API 文档
例程运行效果
本节我们介绍绘制线条的draw_line()方法
API 文档
draw_line 函数可实现在图像上绘制一条线。
image.draw_line(x0, y0, x1, y1, color)
x0, y0：起点坐标。
x1, y1：终点坐标。
color：线的颜色。
img.draw_line(10, 10, 100, 100, color=(255, 0, 0)) # 绘制红色线
我们使用Draw_line方法，绘制一个Yahboom的LOGO
# Import required modules
# 导入所需的模块
import time, os, urandom, sys
# Import display and media related modules
```

### 第2页

```
Function to test display functionality
测试显示功能的函数
# Create main background image with white color
# 创建白色背景的主图像
img = image.Image(DISPLAY_WIDTH, DISPLAY_HEIGHT, image.ARGB8888)
img.clear()
img.draw_rectangle(0, 0, DISPLAY_WIDTH, DISPLAY_HEIGHT,color=
(255,255,255),fill=True)
# Initialize display with ST7701 driver
# 使用ST7701驱动初始化显示器
Display.init(Display.ST7701, width = DISPLAY_WIDTH, height = DISPLAY_HEIGHT,
to_ide = True)
# Initialize media manager
# 初始化媒体管理器
MediaManager.init()
```

### 第3页

```
img.draw_line(start_x + 80, 240, start_x + 100, 240, color=text_color,
thickness=thickness)
img.draw_line(start_x + 100, 240, start_x + 100, 260, color=text_color,
thickness=thickness)
img.draw_line(start_x + 110, 220, start_x + 110, 260, color=text_color,
thickness=thickness)
img.draw_line(start_x + 110, 240, start_x + 130, 240, color=text_color,
thickness=thickness)
img.draw_line(start_x + 130, 240, start_x + 130, 260, color=text_color,
thickness=thickness)
img.draw_line(start_x + 130, 260, start_x + 110, 260, color=text_color,
thickness=thickness)
img.draw_line(start_x + 140, 240, start_x + 160, 240, color=text_color,
thickness=thickness)
img.draw_line(start_x + 160, 240, start_x + 160, 260, color=text_color,
```

### 第4页

```
Display.deinit()
os.exitpoint(os.EXITPOINT_ENABLE_SLEEP)
time.sleep_ms(100)
# Release media resources
# 释放媒体资源
MediaManager.deinit()
if __name__ == "__main__":
# Enable exit points and run display test
# 启用退出点并运行显示测试
os.exitpoint(os.EXITPOINT_ENABLE)
display_test()
例程运行效果
可以看到，我们在屏幕的中心用直线绘制了一个“Yahboom”的字符串
```


## 绘制圆形

**页数:** 3

### 第1页

```
API 文档
draw_circle
例程运行效果
本节我们介绍绘制线条的draw_circle()方法
API 文档
draw_circle
image.draw_circle(x, y, radius[, color[, thickness=1[, fill=False]]])
在图像上绘制一个圆形。参数可以分别传入 x, y, radius，也可以作为元组 (x, y, radius) 一起
color: 表示颜色的 RGB888 元组，适用于灰度或 RGB565 图像，默认为白色。对于灰度图像，还
可以传递像素值（范围 0-255）；对于 RGB565 图像，可以传递字节翻转的 RGB565 值。
thickness: 控制圆形边框的像素宽度，默认为 1。
fill: 设置为 True 时，将填充圆形内部，默认为 False。
该方法返回图像对象，允许通过链式调用其他方法。
# Import required modules
# 导入所需的模块
```

### 第2页

```
# Create main background image with white color
# 创建白色背景的主图像
img = image.Image(DISPLAY_WIDTH, DISPLAY_HEIGHT, image.ARGB8888)
img.clear()
img.draw_rectangle(0, 0, DISPLAY_WIDTH, DISPLAY_HEIGHT,color=
(255,255,255),fill=True)
# Initialize display with ST7701 driver
# 使用ST7701驱动初始化显示器
Display.init(Display.ST7701, width = DISPLAY_WIDTH, height = DISPLAY_HEIGHT,
to_ide = True)
# Initialize media manager
# 初始化媒体管理器
MediaManager.init()
img.draw_circle(320, 240, 150, color=(50, 50, 50), thickness=8) # 外圈
img.draw_circle(320, 240, 130, color=(80, 80, 80), thickness=5) # 内圈
```

### 第3页

```
# Cleanup and deinitialize display
# 清理并反初始化显示器
Display.deinit()
os.exitpoint(os.EXITPOINT_ENABLE_SLEEP)
time.sleep_ms(100)
# Release media resources
# 释放媒体资源
MediaManager.deinit()
if __name__ == "__main__":
# Enable exit points and run display test
# 启用退出点并运行显示测试
os.exitpoint(os.EXITPOINT_ENABLE)
display_test()
例程运行效果
可以看到，我们在屏幕的中心用圆形绘制了一个类似于“机械轴承”或者“车轮”的图形
```


## 绘制矩形

**页数:** 3

### 第1页

```
API 文档
draw_rectangle
例程运行效果
本节我们介绍绘制线条的draw_rectangle()方法
API 文档
draw_rectangle
image.draw_rectangle(x, y, w, h[, color[, thickness=1[, fill=False]]])
在图像上绘制一个矩形。可以分别传入参数 x, y, w, h，也可以作为元组 (x, y, w, h) 一起传
color: 表示颜色的 RGB888 元组，适用于灰度或 RGB565 图像，默认为白色。对于灰度图像，还
可以传递像素值（范围 0-255）；对于 RGB565 图像，可以传递字节翻转的 RGB565 值。
thickness: 控制矩形边框的像素宽度，默认为 1。
fill: 设置为 True 时，将填充矩形内部，默认为 False。
该方法返回图像对象，允许通过链式调用其他方法。
不支持压缩图像和 Bayer 格式图像。
# Import required modules
```

### 第2页

```
# Create main background image with white color
# 创建白色背景的主图像
img = image.Image(DISPLAY_WIDTH, DISPLAY_HEIGHT, image.ARGB8888)
img.clear()
img.draw_rectangle(0, 0, DISPLAY_WIDTH, DISPLAY_HEIGHT,color=
(255,255,255),fill=True)
# Initialize display with ST7701 driver
# 使用ST7701驱动初始化显示器
Display.init(Display.ST7701, width = DISPLAY_WIDTH, height = DISPLAY_HEIGHT,
to_ide = True)
# Initialize media manager
# 初始化媒体管理器
MediaManager.init()
# 主要的装饰性矩形图案 - 居中调整
# 使用不同深浅的天蓝色营造层次感
```

### 第3页

```
except BaseException as e:
print(f"Exception {e}")
# Cleanup and deinitialize display
# 清理并反初始化显示器
Display.deinit()
os.exitpoint(os.EXITPOINT_ENABLE_SLEEP)
time.sleep_ms(100)
# Release media resources
# 释放媒体资源
MediaManager.deinit()
if __name__ == "__main__":
# Enable exit points and run display test
# 启用退出点并运行显示测试
os.exitpoint(os.EXITPOINT_ENABLE)
display_test()
```


## 绘制椭圆

**页数:** 3

### 第1页

```
例程运行效果
本节我们介绍绘制椭圆的draw_ellipse()方法
draw_ellipse函数可实现在图像上绘制一个椭圆。
image.draw_ellipse(cx, cy, rx, ry, color, thickness=1)
cx, cy：椭圆中心的坐标。
rx, ry：椭圆的半径（x轴和y轴方向）。
color：椭圆的颜色。
thickness：椭圆边框的厚度（默认为1）。
详情请参考OpenMV的官方文档
# Import required modules
# 导入所需的模块
import time, os, urandom, sys, math
# Import display and media related modules
# 导入显示和媒体相关模块
from media.display import *
```

### 第2页

```
img.clear()
img.draw_rectangle(0, 0, DISPLAY_WIDTH, DISPLAY_HEIGHT,color=
(255,255,255),fill=True)
# Initialize display with ST7701 driver
# 使用ST7701驱动初始化显示器
Display.init(Display.ST7701, width = DISPLAY_WIDTH, height = DISPLAY_HEIGHT,
to_ide = True)
# Initialize media manager
# 初始化媒体管理器
MediaManager.init()
for i in range(10):
x = randint(0, 2 * img.width()) - img.width() // 2
y = randint(0, 2 * img.height()) - img.height() // 2
rx = randint(0, max(img.height(), img.width()) // 2)
ry = randint(0, max(img.height(), img.width()) // 2)
```


## 绘制箭头

**页数:** 3

### 第1页

```
API 文档
例程运行效果
本节我们介绍绘制线条的draw_arrow()方法
API 文档
image.draw_arrow(x0, y0, x1, y1[, color[, thickness=1]])
在图像上绘制从 (x0, y0) 到 (x1, y1) 的箭头。参数可以分别传入 x0, y0, x1, y1，也可以作为
元组 (x0, y0, x1, y1) 一起传递。
color: 表示颜色的 RGB888 元组，适用于灰度或 RGB565 图像，默认为白色。对于灰度图像，还
可以传递像素值（范围 0-255）；对于 RGB565 图像，可以传递字节翻转的 RGB565 值。
thickness: 控制箭头线条的像素宽度，默认为 1。
该方法返回图像对象，允许通过链式调用其他方法。
不支持压缩图像和 Bayer 格式图像。
# Import required modules
# 导入所需的模块
import time, os, urandom, sys, math
```

### 第2页

```
# 创建白色背景的主图像
img = image.Image(DISPLAY_WIDTH, DISPLAY_HEIGHT, image.ARGB8888)
img.clear()
img.draw_rectangle(0, 0, DISPLAY_WIDTH, DISPLAY_HEIGHT,color=
(255,255,255),fill=True)
# Initialize display with ST7701 driver
# 使用ST7701驱动初始化显示器
Display.init(Display.ST7701, width = DISPLAY_WIDTH, height = DISPLAY_HEIGHT,
to_ide = True)
# Initialize media manager
# 初始化媒体管理器
MediaManager.init()
# 中央主要箭头，象征前进方向
img.draw_arrow(320, 200, 400, 200, color=(0, 191, 255), thickness=5) #
# 辅助箭头，增加层次感
```

### 第3页

```
except BaseException as e:
print(f"Exception {e}")
# Cleanup and deinitialize display
# 清理并反初始化显示器
Display.deinit()
os.exitpoint(os.EXITPOINT_ENABLE_SLEEP)
time.sleep_ms(100)
# Release media resources
# 释放媒体资源
MediaManager.deinit()
if __name__ == "__main__":
# Enable exit points and run display test
# 启用退出点并运行显示测试
os.exitpoint(os.EXITPOINT_ENABLE)
display_test()
```


## 绘制十字准心

**页数:** 3

### 第1页

```
绘制十字准心
绘制十字准心
API 文档
例程运行效果
本节我们介绍绘制十字准心的draw_cross()方法
API 文档
image.draw_cross(x, y[, color[, size=5[, thickness=1]]])
在图像上绘制一个十字标记。参数可以分别传入 x, y，也可以作为元组 (x, y) 一起传递。
color: 表示颜色的 RGB888 元组，适用于灰度或 RGB565 图像，默认为白色。对于灰度图像，还
可以传递像素值（范围 0-255）；对于 RGB565 图像，可以传递字节翻转的 RGB565 值。
size: 控制十字标记的大小，默认为 5。
thickness: 控制十字线条的像素宽度，默认为 1。
该方法返回图像对象，允许通过链式调用其他方法。
不支持压缩图像和 Bayer 格式图像。
# Import required modules
```

### 第2页

```
img = image.Image(DISPLAY_WIDTH, DISPLAY_HEIGHT, image.ARGB8888)
img.clear()
img.draw_rectangle(0, 0, DISPLAY_WIDTH, DISPLAY_HEIGHT,color=
(255,255,255),fill=True)
# Initialize display with ST7701 driver
# 使用ST7701驱动初始化显示器
Display.init(Display.ST7701, width = DISPLAY_WIDTH, height = DISPLAY_HEIGHT,
to_ide = True)
# Initialize media manager
# 初始化媒体管理器
MediaManager.init()
# 中心大十字 - 坐标调整为居中
img.draw_cross(320, 240, color=(0, 191, 255), size=40, thickness=3)
# 内圈小十字环绕 - 坐标调整为居中
for i in range(8):
```

### 第3页

```
MediaManager.deinit()
if __name__ == "__main__":
# Enable exit points and run display test
# 启用退出点并运行显示测试
os.exitpoint(os.EXITPOINT_ENABLE)
display_test()
例程运行效果
可以看到，我们在屏幕的中心使用不同大小和不同色调的十字准心来构建一个放射状绘制了一个图形
```


## 绘制文字

**页数:** 3

### 第1页

```
API 文档
draw_string_advanced
draw_string
例程运行效果
本节我们介绍绘制文字的draw_string_advanced方法
API 文档
【推荐使用】
draw_string_advanced
增强版 draw_string，支持中文显示，并允许用户通过 font 参数自定义字体。
image.draw_string_advanced(x, y, char_size, str, [color, font])
【不推荐使用】
draw_string
image.draw_string(x, y, text[, color[, scale=1[, x_spacing=0[, y_spacing=0[,
mono_space=True]]]]])
从图像的 (x, y) 位置开始绘制 8x10 大小的文本。参数可以分别传入 x, y，也可以作为元组 (x,
```

### 第2页

```
# Import required modules
# 导入所需的模块
import time, os, urandom, sys, math
# Import display and media related modules
# 导入显示和媒体相关模块
from media.display import *
from media.media import *
# Define display resolution constants
# 定义显示分辨率常量
DISPLAY_WIDTH = 640
DISPLAY_HEIGHT = 480
def display_test():
Function to test display functionality
测试显示功能的函数
# Create main background image with white color
```

### 第3页

```
# 释放媒体资源
MediaManager.deinit()
if __name__ == "__main__":
# Enable exit points and run display test
# 启用退出点并运行显示测试
os.exitpoint(os.EXITPOINT_ENABLE)
display_test()
例程运行效果
可以看到，我们在屏幕的中心用直线绘制了一个“Hello World”和“你好，世界！”的字符串
```


## 绘制关键点

**页数:** 5

### 第1页

```
什么是关键点？
API 文档
例程运行效果
本节我们介绍绘制关键点的draw_keypoints方法
代码位于 [源码汇总 / 03.Drawing / 07.keypoints_drawing.py]
什么是关键点？
这里的关键点（keypoints）是指图像中的特征点，通常是图像中比较显著或者独特的点，具体来说：
特征点的特性：
这些点通常是图像中的角点、边缘交叉点等具有显著特征的位置
它们在图像的不同视角下都容易被识别
这些点的周围像素值变化较大，使其具有独特性
实际应用中的关键点可能是：
纹理丰富区域的特征点
图案中的显著交叉点
物体轮廓上的重要点
```

### 第2页

```
roi 是感兴趣区域的矩形元组 (x, y, w, h)。若未指定，默认 ROI 为整个图像。操作范围仅限
于该区域内的像素。
threshold 控制提取关键点的数量（取值范围为 0-255）。对于默认的 AGAST 角点检测器，该值
应设为约 20；对于 FAST 角点检测器，该值应设为约 60 至 80。阈值越低，提取的角点越多。
normalized 是布尔值。若为 True，则在多分辨率下关闭关键点提取。若您不关心处理扩展问
题，且希望算法运行更快，则将其设置为 True。
scale_factor 是一个大于 1.0 的浮点数。较高的比例因子运行速度较快，但图像匹配效果相对较
差。理想值介于 1.35 和 1.5 之间。
max_keypoints 是关键点对象能够容纳的最大关键点数量。若关键点对象过大导致内存问题，请
适当降低该值。
corner_detector 是提取关键点所使用的角点检测器算法。可选值为 image.CORNER_FAST 或
image.CORNER_AGAST。FAST 角点检测器速度较快，但准确度较低。
注意： 此方法仅支持灰度图像。
image.draw_keypoints(keypoints[, color[, size=10[, thickness=1[, fill=False]]]])
在图像上绘制特征点。
```

### 第3页

```
# Configure channel 1 output format to 640x480 RGB565
# 配置通道1输出格式为640x480 RGB565
sensor.set_framesize(width=640, height=480, chn=CAM_CHN_ID_1)
sensor.set_pixformat(Sensor.RGB565, chn=CAM_CHN_ID_1)
sensor.set_framesize(width=640, height=480, chn=CAM_CHN_ID_0)
sensor.set_pixformat(Sensor.GRAYSCALE, chn=CAM_CHN_ID_0)
return sensor
def main():
Main function to run camera preview
运行摄像头预览的主函数
sensor = None
roi = (220, 140, 200, 200) # 从(110,70)开始，宽高都是100像素
# Initialize camera sensor
# 初始化摄像头传感器
sensor = init_sensor()
```

### 第4页

```
size=8, # 特征点大小
thickness=4, # 线条粗细
fill=True # 填充特征点
# Display captured frame
# 显示捕获的帧
Display.show_image(img)
except KeyboardInterrupt:
print("User interrupted the program")
print("用户中断了程序")
except Exception as e:
print(f"An error occurred: {str(e)}")
print(f"发生错误: {str(e)}")
finally:
# Cleanup section
# 清理部分
```


## 线段检测

**页数:** 7

### 第1页

```
例程实验效果简介
find_line_segments
例程实验效果简介
本节例程代码位于：【源码汇总 / 04.Detecting / 01.find_lines】
我们用CanMV IDE打开例程代码，将K230用USB连接到电脑上
点击CanMV IDE左下角的运行按钮，
将K230的摄像头对准线段
可以看到屏幕上会标记出画面中的线段（如果没有屏幕就看帧缓冲区）
K230识别结果：
```

### 第2页

```
本节我们要用的的外设主要是摄像头模块
线段检测由 K230中的 find_line_segments() 方法实现，该方法属于image模块
例程使用的代码如下：
*以【源码汇总 / 04.Detecting / 01.find_lines.py】文件内容为准
# 导入必要的模块：时间、操作系统、系统、垃圾回收
# (Import required modules: time, operating system, system, garbage collection)
import time, os, sys, gc
# 导入媒体相关模块：传感器、显示、媒体管理
# (Import media-related modules: sensor, display, media management)
from media.sensor import *
from media.display import *
from media.media import *
# 导入PipeLine库，用于图像处理Pipeline和性能计时
# (Import PipeLine library for image processing pipeline and performance timing)
from libs.PipeLine import PipeLine, ScopedTiming
```

### 第3页

```
# (Set display resolution constants)
DISPLAY_WIDTH = 640
DISPLAY_HEIGHT = 480
def scale_coordinates(data_tuple, target_resolution="640x480"):
# 声明全局变量
# (Declare global variables)
global PICTURE_WIDTH, PICTURE_HEIGHT
将160x120分辨率下的坐标元组等比例缩放到目标分辨率
(Scale coordinate tuple from 160x120 resolution proportionally to target
resolution)
参数 (Parameters):
data_tuple: 包含坐标信息的元组 (x1, y1, x2, y2)
(Tuple containing coordinate information (x1, y1, x2, y2))
target_resolution: 目标分辨率，可选 "640x480" 或 "640x480"
(Target resolution, optional "640x480" or "640x480")
```

### 第4页

```
scaled_y1 = round(y1 * scale_y)
scaled_x2 = round(x2 * scale_x)
scaled_y2 = round(y2 * scale_y)
# 计算缩放后线段的长度（欧几里得距离）
# (Calculate length of scaled line segment (Euclidean distance))
dx = scaled_x2 - scaled_x1
dy = scaled_y2 - scaled_y1
length = round((dx**2 + dy**2)**0.5)
# 返回缩放后的坐标元组
# (Return tuple of scaled coordinates)
return (scaled_x1, scaled_y1, scaled_x2, scaled_y2)
# 设置显示模式为LCD
# (Set display mode to LCD)
display_mode = "LCD"
# 创建图像处理Pipeline，设置RGB888格式尺寸和显示尺寸
```

### 第5页

```
# 在OSD3层显示图像
# (Display the image on OSD3 layer)
Display.show_image(img, 0, 0, Display.LAYER_OSD3)
# 短暂休眠微秒级延时，避免CPU过度占用
# (Brief microsecond sleep to avoid excessive CPU usage)
time.sleep_us(1)
本节代码的基本结构如下
导入和初始化部分：
导入了基础模块（time, os, sys, gc）用于系统操作和内存管理
导入了媒体相关模块，用于处理图像采集、显示等功能
导入了PipeLine库，用于图像处理Pipeline和性能计时
定义了两组分辨率常量：
图像处理分辨率：160x120
显示分辨率：640x480
scale_coordinates函数：
```

### 第6页

```
这一节代码中，我们没有使用更常规的方式去做线段检测，而是借助K230支持多个图层的特性
用较低的分辨率去检测图形，然后放缩结果到高分辨的背景图像中
这样操作后，程序运行的帧率会显著的增高
本章后续的所有代码则用的是原始的检测方法，代码会更简单，但是帧率会降低不少
find_line_segments
image.find_line_segments([roi[, merge_distance=0[, max_theta_difference=15]]])
使用霍夫转换来查找图像中的线段。返回一个 image.line 对象的列表。
roi 是一个用以复制的矩形的感兴趣区域(x, y, w, h)。如果未指定， ROI 即图像矩形。操作范围仅限于roi
区域内的像素。
merge_distance 指定两条线段之间的可以相互分开而不被合并的最大像素数。
max_theta_difference 是上面 merge_distancede 要合并的的两个线段的最大角度差值。
此方法使用LSD库（也被OpenCV使用）来查找图像中的线段。这有点慢，但是非常准确，线段不
不支持压缩图像和bayer图像。
霍夫变换是一种从图像中检测直线、圆等几何形状的数学方法。
打个比方，想象你面前有一张散落着很多点的图纸。
```


## 矩形检测

**页数:** 5

### 第1页

```
例程实验效果简介
矩形检测函数
find_rects()
例程实验效果简介
本节例程代码位于：【源码汇总 / 04.Detecting / 02.find_rects.py】
我们用CanMV IDE打开例程代码，将K230用USB连接到电脑上
点击CanMV IDE左下角的运行按钮，
将K230的摄像头对准矩形框
可以看到屏幕上会标记出画面中的 矩形（如果没有屏幕就看帧缓冲区）
【K230识别】
```

### 第2页

```
本节我们要用的的外设主要是摄像头模块
这一节的代码和上节检测线段在逻辑上是一致的，区别在于使用了find_rects方法去检测矩形边框
矩形检测由 K230中的 find_rects() 方法实现，该方法属于image模块
# 导入必要的模块 Import required modules
import time, os, sys
from media.sensor import *
from media.display import *
from media.media import *
# 图像分辨率设置 Image resolution settings
PICTURE_WIDTH = 400
PICTURE_HEIGHT = 240
# 摄像头配置 Camera configuration
sensor = None
# 显示模式选择 Display mode selection
# 可选: "VIRT", "LCD"
```

### 第3页

```
elif DISPLAY_MODE == "LCD":
DISPLAY_WIDTH = 800
DISPLAY_HEIGHT = 480
raise ValueError("Unknown DISPLAY_MODE, please select 'VIRT', 'LCD'")
# 创建时钟对象用于FPS计算 Create clock object for FPS calculation
clock = time.clock()
# 初始化摄像头 Initialize camera
sensor = Sensor(id=2)
sensor.reset()
# 设置图像分辨率和格式 Set image resolution and format
sensor.set_framesize(width=PICTURE_WIDTH, height=PICTURE_HEIGHT,
chn=CAM_CHN_ID_0)
sensor.set_pixformat(Sensor.RGB565, chn=CAM_CHN_ID_0)
# 初始化显示器 Initialize display
if DISPLAY_MODE == "VIRT":
```

### 第4页

```
except BaseException as e:
print(f"Exception: {e}")
finally:
# 清理资源 Cleanup resources
if isinstance(sensor, Sensor):
sensor.stop()
Display.deinit()
os.exitpoint(os.EXITPOINT_ENABLE_SLEEP)
time.sleep_ms(100)
MediaManager.deinit()
设置图像分辨率(400x240)
支持两种显示模式：虚拟显示器(VIRT, 1920x1080)和LCD显示器(800x480)
主要功能流程：
初始化摄像头，设置分辨率和RGB565颜色格式
初始化显示器
```


## 圆形检测

**页数:** 5

### 第1页

```
例程实验效果简介
圆形检测函数
find_rects
例程实验效果简介
本节例程代码位于：【源码汇总 / 04.Detecting / 03.find_circles.py】
我们用CanMV IDE打开例程代码，将K230用usb连接到电脑上
点击CanMV IDE左下角的运行按钮，
将K230的摄像头对准线段
可以看到屏幕上会标记出画面中的圆形（如果没有屏幕就看帧缓冲区）
【K230识别结果】
```

### 第2页

```
本节我们要用的的外设主要是摄像头模块
线段检测由 K230中的 find_circles() 方法实现，该方法属于image模块
import time, os, sys
from media.sensor import *
from media.display import *
from media.media import *
# 设置图像捕获分辨率 / Set picture capture resolution
PICTURE_WIDTH = 400
PICTURE_HEIGHT = 240
# 显示模式："VIRT"用于无屏幕情况，"LCD"用于有屏幕情况
# Display mode: "VIRT" for virtual display, "LCD" for physical screen
DISPLAY_MODE = "LCD"
# 根据显示模式设置显示分辨率 / Set display resolution based on mode
if DISPLAY_MODE == "VIRT":
# 虚拟显示器模式(1920x1080) / Virtual display mode
```

### 第3页

```
def init_sensor():
"""初始化传感器 / Initialize sensor"""
sensor = Sensor(id=2)
sensor.reset()
sensor.set_framesize(width=PICTURE_WIDTH, height=PICTURE_HEIGHT,
chn=CAM_CHN_ID_0)
sensor.set_pixformat(Sensor.RGB565, chn=CAM_CHN_ID_0)
return sensor
def init_display():
"""初始化显示器 / Initialize display"""
if DISPLAY_MODE == "VIRT":
Display.init(Display.VIRT, width=DISPLAY_WIDTH, height=DISPLAY_HEIGHT,
fps=60)
elif DISPLAY_MODE == "LCD":
Display.init(Display.ST7701, width=DISPLAY_WIDTH, height=DISPLAY_HEIGHT,
```

### 第4页

```
print(f"发生错误 / Error occurred: {e}")
finally:
# 清理资源 / Cleanup resources
if 'sensor' in locals() and isinstance(sensor, Sensor):
sensor.stop()
Display.deinit()
os.exitpoint(os.EXITPOINT_ENABLE_SLEEP)
time.sleep_ms(100)
MediaManager.deinit()
if __name__ == "__main__":
main()
支持两种显示模式：虚拟显示器(VIRT, 1920x1080)和LCD屏幕(640x480)
根据选择的显示模式设置相应的显示分辨率
核心功能函数
init_sensor(): 初始化摄像头传感器，设置图像分辨率和格式
```


## 红色追踪

读取失败

## 颜色追踪

读取失败

## 颜色识别

读取失败

## AprilTag识别

读取失败

## 二维码识别

读取失败

## AI数字识别

读取失败

## AI人脸检测(基础)

读取失败

## AI人脸检测

读取失败

## AI手势识别

读取失败

## AI手掌识别

读取失败

## AI身份证识别

读取失败

## AI OCR识别

读取失败


# ===== 追加: LVGL + 绘制 + 检测 =====


## LVGL第三方文档

**页数:** 995

### 第1页

```
LVGL Documentation 8.3
LVGL community
May 06, 2024
```

### 第2页

```
CONTENTS
1 Introduction 2
1.1 Keyfeatures . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 2
1.2 Requirements . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
1.3 License . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
1.4 Repositorylayout . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
1.5 Releasepolicy. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
1.6 FAQ . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4
2 Examples 8
2.1 Getstarted . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8
2.2 Styles . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 13
2.3 Animations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 30
2.4 Events. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 40
2.5 Layouts . . . . . . . 
```

### 第3页

```
5.6 Layers. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 378
5.7 Events. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 380
5.8 Inputdevices . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 388
5.9 Displays . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 398
5.10 Colors . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 404
5.11 Fonts . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 413
5.12 Images . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 420
5.13 Filesystem . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 433
5.14 Animations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 441
5.15 Timers . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 461
5.16 Drawing. . . . . . . . . . . . .
```

### 第4页

```
11.5 v8.3.73May2023 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 902
11.6 v8.3.63April2023 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 903
11.7 v8.3.57February2023 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 904
11.8 v8.3.415December2022 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 904
11.9 v8.3.306October2022 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 905
11.10 v8.3.227September2022 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 905
11.11 v8.3.125July2022 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 906
11.12 v8.3.06July2022 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 907
11.13 v8.2.031January2022 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 915
11.14 v8.1.010November2021 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 922
11.15 v8.0.2(16.07.2021). . . . . . . . . . . . . . . . . . . . . . . . . 
```

### 第5页

```
LVGLDocumentation8.3
PDFversion: LVGL.pdf
CONTENTS 1
```

### 第6页

```
CHAPTER
INTRODUCTION
LVGL(LightandVersatileGraphicsLibrary)isafreeandopen-sourcegraphicslibraryprovidingeverythingyouneed
tocreateanembeddedGUIwitheasy-to-usegraphicalelements,beautifulvisualeffectsandalowmemoryfootprint.
1.1 Key features
• Powerfulbuildingblockssuchasbuttons,charts,lists,sliders,images,etc.
• Advancedgraphicswithanimations,anti-aliasing,opacity,smoothscrolling
• Variousinputdevicessuchastouchpad,mouse,keyboard,encoder,etc.
• Multi-languagesupportwithUTF-8encoding
• Multi-displaysupport,i.e. usemultipleTFT,monochromedisplayssimultaneously
• FullycustomizablegraphicelementswithCSS-likestyles
• Hardwareindependent: usewithanymicrocontrollerordisplay
• Scalable: abletooperatewithlittlememory(64kBFlash,16kBRAM)
• OS,externalmemoryandGPUaresupportedbutnotrequired
• Singleframebufferoperationevenwithadvancedgraphiceffects
• WritteninCformaximalcompatibility(C++compatible)
• SimulatortostartembeddedGUIdesignonaPCwithoutembeddedhardware
• BindingtoMicroPython
• Tutorials,examples,themesforrapidGUIdesign
• DocumentationisavailableonlineandasPDF
```


## 绘制圆形

**页数:** 3

### 第1页

```
API 文档
draw_circle
例程运行效果
本节我们介绍绘制线条的draw_circle()方法
API 文档
draw_circle
image.draw_circle(x, y, radius[, color[, thickness=1[, fill=False]]])
在图像上绘制一个圆形。参数可以分别传入 x, y, radius，也可以作为元组 (x, y, radius) 一起
color: 表示颜色的 RGB888 元组，适用于灰度或 RGB565 图像，默认为白色。对于灰度图像，还
可以传递像素值（范围 0-255）；对于 RGB565 图像，可以传递字节翻转的 RGB565 值。
thickness: 控制圆形边框的像素宽度，默认为 1。
fill: 设置为 True 时，将填充圆形内部，默认为 False。
该方法返回图像对象，允许通过链式调用其他方法。
# Import required modules
# 导入所需的模块
import time, os, urandom, sys, math
# Import display and media related modules
# 导入显示和媒体相关模块
from media.display import *
from media.media import *
```

### 第2页

```
# Create main background image with white color
# 创建白色背景的主图像
img = image.Image(DISPLAY_WIDTH, DISPLAY_HEIGHT, image.ARGB8888)
img.clear()
img.draw_rectangle(0, 0, DISPLAY_WIDTH, DISPLAY_HEIGHT,color=
(255,255,255),fill=True)
# Initialize display with ST7701 driver
# 使用ST7701驱动初始化显示器
Display.init(Display.ST7701, width = DISPLAY_WIDTH, height = DISPLAY_HEIGHT,
to_ide = True)
# Initialize media manager
# 初始化媒体管理器
MediaManager.init()
img.draw_circle(320, 240, 150, color=(50, 50, 50), thickness=8) # 外圈
img.draw_circle(320, 240, 130, color=(80, 80, 80), thickness=5) # 内圈
# 中心轮毂
img.draw_circle(320, 240, 40, color=(100, 100, 100), fill=True) # 填充
img.draw_circle(320, 240, 40, color=(50, 50, 50), thickness=3) # 轮毂边
img.draw_circle(320, 240, 15, color=(30, 30, 30), fill=True) # 轮毂中
for i in range(8):
```

### 第3页

```
# Cleanup and deinitialize display
# 清理并反初始化显示器
Display.deinit()
os.exitpoint(os.EXITPOINT_ENABLE_SLEEP)
time.sleep_ms(100)
# Release media resources
# 释放媒体资源
MediaManager.deinit()
if __name__ == "__main__":
# Enable exit points and run display test
# 启用退出点并运行显示测试
os.exitpoint(os.EXITPOINT_ENABLE)
display_test()
例程运行效果
可以看到，我们在屏幕的中心用圆形绘制了一个类似于“机械轴承”或者“车轮”的图形
```


## 绘制矩形

**页数:** 3

### 第1页

```
API 文档
draw_rectangle
例程运行效果
本节我们介绍绘制线条的draw_rectangle()方法
API 文档
draw_rectangle
image.draw_rectangle(x, y, w, h[, color[, thickness=1[, fill=False]]])
在图像上绘制一个矩形。可以分别传入参数 x, y, w, h，也可以作为元组 (x, y, w, h) 一起传
color: 表示颜色的 RGB888 元组，适用于灰度或 RGB565 图像，默认为白色。对于灰度图像，还
可以传递像素值（范围 0-255）；对于 RGB565 图像，可以传递字节翻转的 RGB565 值。
thickness: 控制矩形边框的像素宽度，默认为 1。
fill: 设置为 True 时，将填充矩形内部，默认为 False。
该方法返回图像对象，允许通过链式调用其他方法。
不支持压缩图像和 Bayer 格式图像。
# Import required modules
# 导入所需的模块
import time, os, urandom, sys, math
# Import display and media related modules
# 导入显示和媒体相关模块
from media.display import *
```

### 第2页

```
# Create main background image with white color
# 创建白色背景的主图像
img = image.Image(DISPLAY_WIDTH, DISPLAY_HEIGHT, image.ARGB8888)
img.clear()
img.draw_rectangle(0, 0, DISPLAY_WIDTH, DISPLAY_HEIGHT,color=
(255,255,255),fill=True)
# Initialize display with ST7701 driver
# 使用ST7701驱动初始化显示器
Display.init(Display.ST7701, width = DISPLAY_WIDTH, height = DISPLAY_HEIGHT,
to_ide = True)
# Initialize media manager
# 初始化媒体管理器
MediaManager.init()
# 主要的装饰性矩形图案 - 居中调整
# 使用不同深浅的天蓝色营造层次感
# 深色天蓝色 - 中央水平线
img.draw_rectangle(120, 160, 400, 160, color=(0, 191, 255), thickness=2)
# 左侧装饰性小矩形
img.draw_rectangle(120, 160, 50, 50, color=(135, 206, 235), fill=True)
# 浅天蓝色
```

### 第3页

```
except BaseException as e:
print(f"Exception {e}")
# Cleanup and deinitialize display
# 清理并反初始化显示器
Display.deinit()
os.exitpoint(os.EXITPOINT_ENABLE_SLEEP)
time.sleep_ms(100)
# Release media resources
# 释放媒体资源
MediaManager.deinit()
if __name__ == "__main__":
# Enable exit points and run display test
# 启用退出点并运行显示测试
os.exitpoint(os.EXITPOINT_ENABLE)
display_test()
例程运行效果
```


## 绘制椭圆

**页数:** 3

### 第1页

```
例程运行效果
本节我们介绍绘制椭圆的draw_ellipse()方法
draw_ellipse函数可实现在图像上绘制一个椭圆。
image.draw_ellipse(cx, cy, rx, ry, color, thickness=1)
cx, cy：椭圆中心的坐标。
rx, ry：椭圆的半径（x轴和y轴方向）。
color：椭圆的颜色。
thickness：椭圆边框的厚度（默认为1）。
详情请参考OpenMV的官方文档
# Import required modules
# 导入所需的模块
import time, os, urandom, sys, math
# Import display and media related modules
# 导入显示和媒体相关模块
from media.display import *
from media.media import *
from random import randint
# Define display resolution constants
# 定义显示分辨率常量
DISPLAY_WIDTH = 640
```

### 第2页

```
img.clear()
img.draw_rectangle(0, 0, DISPLAY_WIDTH, DISPLAY_HEIGHT,color=
(255,255,255),fill=True)
# Initialize display with ST7701 driver
# 使用ST7701驱动初始化显示器
Display.init(Display.ST7701, width = DISPLAY_WIDTH, height = DISPLAY_HEIGHT,
to_ide = True)
# Initialize media manager
# 初始化媒体管理器
MediaManager.init()
for i in range(10):
x = randint(0, 2 * img.width()) - img.width() // 2
y = randint(0, 2 * img.height()) - img.height() // 2
rx = randint(0, max(img.height(), img.width()) // 2)
ry = randint(0, max(img.height(), img.width()) // 2)
rot = randint(0, 360)
r = randint(0, 127) + 128
g = randint(0, 127) + 128
b = randint(0, 127) + 128
# 如果第一个参数是缩放器，则此方法需要传递x，y，半径x 和 半径y。
```

*(第3页无文字)*


## 绘制箭头

**页数:** 3

### 第1页

```
API 文档
例程运行效果
本节我们介绍绘制线条的draw_arrow()方法
API 文档
image.draw_arrow(x0, y0, x1, y1[, color[, thickness=1]])
在图像上绘制从 (x0, y0) 到 (x1, y1) 的箭头。参数可以分别传入 x0, y0, x1, y1，也可以作为
元组 (x0, y0, x1, y1) 一起传递。
color: 表示颜色的 RGB888 元组，适用于灰度或 RGB565 图像，默认为白色。对于灰度图像，还
可以传递像素值（范围 0-255）；对于 RGB565 图像，可以传递字节翻转的 RGB565 值。
thickness: 控制箭头线条的像素宽度，默认为 1。
该方法返回图像对象，允许通过链式调用其他方法。
不支持压缩图像和 Bayer 格式图像。
# Import required modules
# 导入所需的模块
import time, os, urandom, sys, math
# Import display and media related modules
# 导入显示和媒体相关模块
from media.display import *
from media.media import *
# Define display resolution constants
```

### 第2页

```
# 创建白色背景的主图像
img = image.Image(DISPLAY_WIDTH, DISPLAY_HEIGHT, image.ARGB8888)
img.clear()
img.draw_rectangle(0, 0, DISPLAY_WIDTH, DISPLAY_HEIGHT,color=
(255,255,255),fill=True)
# Initialize display with ST7701 driver
# 使用ST7701驱动初始化显示器
Display.init(Display.ST7701, width = DISPLAY_WIDTH, height = DISPLAY_HEIGHT,
to_ide = True)
# Initialize media manager
# 初始化媒体管理器
MediaManager.init()
# 中央主要箭头，象征前进方向
img.draw_arrow(320, 200, 400, 200, color=(0, 191, 255), thickness=5) #
# 辅助箭头，增加层次感
img.draw_arrow(300, 180, 380, 180, color=(135, 206, 235), thickness=3)
# 浅天蓝色
img.draw_arrow(340, 220, 420, 220, color=(135, 206, 235), thickness=3)
# 浅天蓝色
# 对角线箭头，增加动感
```

### 第3页

```
except BaseException as e:
print(f"Exception {e}")
# Cleanup and deinitialize display
# 清理并反初始化显示器
Display.deinit()
os.exitpoint(os.EXITPOINT_ENABLE_SLEEP)
time.sleep_ms(100)
# Release media resources
# 释放媒体资源
MediaManager.deinit()
if __name__ == "__main__":
# Enable exit points and run display test
# 启用退出点并运行显示测试
os.exitpoint(os.EXITPOINT_ENABLE)
display_test()
例程运行效果
```


## 绘制十字准心

**页数:** 3

### 第1页

```
绘制十字准心
绘制十字准心
API 文档
例程运行效果
本节我们介绍绘制十字准心的draw_cross()方法
API 文档
image.draw_cross(x, y[, color[, size=5[, thickness=1]]])
在图像上绘制一个十字标记。参数可以分别传入 x, y，也可以作为元组 (x, y) 一起传递。
color: 表示颜色的 RGB888 元组，适用于灰度或 RGB565 图像，默认为白色。对于灰度图像，还
可以传递像素值（范围 0-255）；对于 RGB565 图像，可以传递字节翻转的 RGB565 值。
size: 控制十字标记的大小，默认为 5。
thickness: 控制十字线条的像素宽度，默认为 1。
该方法返回图像对象，允许通过链式调用其他方法。
不支持压缩图像和 Bayer 格式图像。
# Import required modules
# 导入所需的模块
import time, os, urandom, sys, math
# Import display and media related modules
# 导入显示和媒体相关模块
from media.display import *
```

### 第2页

```
img = image.Image(DISPLAY_WIDTH, DISPLAY_HEIGHT, image.ARGB8888)
img.clear()
img.draw_rectangle(0, 0, DISPLAY_WIDTH, DISPLAY_HEIGHT,color=
(255,255,255),fill=True)
# Initialize display with ST7701 driver
# 使用ST7701驱动初始化显示器
Display.init(Display.ST7701, width = DISPLAY_WIDTH, height = DISPLAY_HEIGHT,
to_ide = True)
# Initialize media manager
# 初始化媒体管理器
MediaManager.init()
# 中心大十字 - 坐标调整为居中
img.draw_cross(320, 240, color=(0, 191, 255), size=40, thickness=3)
# 内圈小十字环绕 - 坐标调整为居中
for i in range(8):
angle = i * (360 / 8) # 均匀分布在圆周上
x = int(320 + 50 * math.cos(math.radians(angle)))
y = int(240 + 50 * math.sin(math.radians(angle)))
img.draw_cross(x, y, color=(135, 206, 235), size=15, thickness=2)
# 外圈更小的十字 - 坐标调整为居中
```

### 第3页

```
MediaManager.deinit()
if __name__ == "__main__":
# Enable exit points and run display test
# 启用退出点并运行显示测试
os.exitpoint(os.EXITPOINT_ENABLE)
display_test()
例程运行效果
可以看到，我们在屏幕的中心使用不同大小和不同色调的十字准心来构建一个放射状绘制了一个图形
```


## 绘制文字

**页数:** 3

### 第1页

```
API 文档
draw_string_advanced
draw_string
例程运行效果
本节我们介绍绘制文字的draw_string_advanced方法
API 文档
【推荐使用】
draw_string_advanced
增强版 draw_string，支持中文显示，并允许用户通过 font 参数自定义字体。
image.draw_string_advanced(x, y, char_size, str, [color, font])
【不推荐使用】
draw_string
image.draw_string(x, y, text[, color[, scale=1[, x_spacing=0[, y_spacing=0[,
mono_space=True]]]]])
从图像的 (x, y) 位置开始绘制 8x10 大小的文本。参数可以分别传入 x, y，也可以作为元组 (x,
y) 一起传递。
text: 要绘制的字符串，换行符 \n、\r 或 \r\n 用于将光标移动到下一行。
color: 表示颜色的 RGB888 元组，适用于灰度或 RGB565 图像，默认为白色。对于灰度图像，还
可以传递像素值（范围 0-255）；对于 RGB565 图像，可以传递字节翻转的 RGB565 值。
scale: 控制文本的缩放比例，默认为 1。只能为整数。
```

### 第2页

```
# Import required modules
# 导入所需的模块
import time, os, urandom, sys, math
# Import display and media related modules
# 导入显示和媒体相关模块
from media.display import *
from media.media import *
# Define display resolution constants
# 定义显示分辨率常量
DISPLAY_WIDTH = 640
DISPLAY_HEIGHT = 480
def display_test():
Function to test display functionality
测试显示功能的函数
# Create main background image with white color
# 创建白色背景的主图像
img = image.Image(DISPLAY_WIDTH, DISPLAY_HEIGHT, image.ARGB8888)
img.clear()
img.draw_rectangle(0, 0, DISPLAY_WIDTH, DISPLAY_HEIGHT,color=
(255,255,255),fill=True)
```

### 第3页

```
# 释放媒体资源
MediaManager.deinit()
if __name__ == "__main__":
# Enable exit points and run display test
# 启用退出点并运行显示测试
os.exitpoint(os.EXITPOINT_ENABLE)
display_test()
例程运行效果
可以看到，我们在屏幕的中心用直线绘制了一个“Hello World”和“你好，世界！”的字符串
```


## 绘制关键点

**页数:** 5

### 第1页

```
什么是关键点？
API 文档
例程运行效果
本节我们介绍绘制关键点的draw_keypoints方法
代码位于 [源码汇总 / 03.Drawing / 07.keypoints_drawing.py]
什么是关键点？
这里的关键点（keypoints）是指图像中的特征点，通常是图像中比较显著或者独特的点，具体来说：
特征点的特性：
这些点通常是图像中的角点、边缘交叉点等具有显著特征的位置
它们在图像的不同视角下都容易被识别
这些点的周围像素值变化较大，使其具有独特性
实际应用中的关键点可能是：
纹理丰富区域的特征点
图案中的显著交叉点
物体轮廓上的重要点
由于寻找关键点对性能消耗较大，所以我们减少了识别的区域，只识别屏幕最中心的部分的关键点
API 文档
image.find_keypoints([roi[, threshold=20[, normalized=False[, scale_factor=1.5[,
max_keypoints=100[, corner_detector=image.CORNER_AGAST]]]]]])
该函数从指定的 ROI 元组 (x, y, w, h) 中提取 ORB 关键点。您可以使用
```

### 第2页

```
roi 是感兴趣区域的矩形元组 (x, y, w, h)。若未指定，默认 ROI 为整个图像。操作范围仅限
于该区域内的像素。
threshold 控制提取关键点的数量（取值范围为 0-255）。对于默认的 AGAST 角点检测器，该值
应设为约 20；对于 FAST 角点检测器，该值应设为约 60 至 80。阈值越低，提取的角点越多。
normalized 是布尔值。若为 True，则在多分辨率下关闭关键点提取。若您不关心处理扩展问
题，且希望算法运行更快，则将其设置为 True。
scale_factor 是一个大于 1.0 的浮点数。较高的比例因子运行速度较快，但图像匹配效果相对较
差。理想值介于 1.35 和 1.5 之间。
max_keypoints 是关键点对象能够容纳的最大关键点数量。若关键点对象过大导致内存问题，请
适当降低该值。
corner_detector 是提取关键点所使用的角点检测器算法。可选值为 image.CORNER_FAST 或
image.CORNER_AGAST。FAST 角点检测器速度较快，但准确度较低。
注意： 此方法仅支持灰度图像。
image.draw_keypoints(keypoints[, color[, size=10[, thickness=1[, fill=False]]]])
在图像上绘制特征点。
color：指定颜色，适用于灰度或 RGB565 图像。默认为白色。对于灰度图像，可以传递灰度值
（0-255）；对于 RGB565 图像，可以传递反向字节序的 RGB565 值。
size：控制特征点的大小。
thickness：控制线条的粗细（以像素为单位）。
fill：如果为 True，则填充特征点。
```

### 第3页

```
# Configure channel 1 output format to 640x480 RGB565
# 配置通道1输出格式为640x480 RGB565
sensor.set_framesize(width=640, height=480, chn=CAM_CHN_ID_1)
sensor.set_pixformat(Sensor.RGB565, chn=CAM_CHN_ID_1)
sensor.set_framesize(width=640, height=480, chn=CAM_CHN_ID_0)
sensor.set_pixformat(Sensor.GRAYSCALE, chn=CAM_CHN_ID_0)
return sensor
def main():
Main function to run camera preview
运行摄像头预览的主函数
sensor = None
roi = (220, 140, 200, 200) # 从(110,70)开始，宽高都是100像素
# Initialize camera sensor
# 初始化摄像头传感器
sensor = init_sensor()
# Initialize virtual display with 640x480 resolution
# 初始化640x480分辨率的虚拟显示
Display.init(Display.VIRT, width=640, height=480, to_ide=True)
# Initialize media management
# 初始化媒体管理
```

### 第4页

```
size=8, # 特征点大小
thickness=4, # 线条粗细
fill=True # 填充特征点
# Display captured frame
# 显示捕获的帧
Display.show_image(img)
except KeyboardInterrupt:
print("User interrupted the program")
print("用户中断了程序")
except Exception as e:
print(f"An error occurred: {str(e)}")
print(f"发生错误: {str(e)}")
finally:
# Cleanup section
# 清理部分
# Stop sensor if initialized
# 如果传感器已初始化则停止
if isinstance(sensor, Sensor):
sensor.stop()
# Deinitialize display
```

*(第5页无文字)*


## 圆形检测

**页数:** 5

### 第1页

```
例程实验效果简介
圆形检测函数
find_rects
例程实验效果简介
本节例程代码位于：【源码汇总 / 04.Detecting / 03.find_circles.py】
我们用CanMV IDE打开例程代码，将K230用usb连接到电脑上
点击CanMV IDE左下角的运行按钮，
将K230的摄像头对准线段
可以看到屏幕上会标记出画面中的圆形（如果没有屏幕就看帧缓冲区）
【K230识别结果】
```

### 第2页

```
本节我们要用的的外设主要是摄像头模块
线段检测由 K230中的 find_circles() 方法实现，该方法属于image模块
import time, os, sys
from media.sensor import *
from media.display import *
from media.media import *
# 设置图像捕获分辨率 / Set picture capture resolution
PICTURE_WIDTH = 400
PICTURE_HEIGHT = 240
# 显示模式："VIRT"用于无屏幕情况，"LCD"用于有屏幕情况
# Display mode: "VIRT" for virtual display, "LCD" for physical screen
DISPLAY_MODE = "LCD"
# 根据显示模式设置显示分辨率 / Set display resolution based on mode
if DISPLAY_MODE == "VIRT":
# 虚拟显示器模式(1920x1080) / Virtual display mode
DISPLAY_WIDTH = ALIGN_UP(1920, 16) # 确保宽度16字节对齐 / Ensure width is 16-
byte aligned
DISPLAY_HEIGHT = 1080
elif DISPLAY_MODE == "LCD":
DISPLAY_WIDTH = 640
```

### 第3页

```
def init_sensor():
"""初始化传感器 / Initialize sensor"""
sensor = Sensor(id=2)
sensor.reset()
sensor.set_framesize(width=PICTURE_WIDTH, height=PICTURE_HEIGHT,
chn=CAM_CHN_ID_0)
sensor.set_pixformat(Sensor.RGB565, chn=CAM_CHN_ID_0)
return sensor
def init_display():
"""初始化显示器 / Initialize display"""
if DISPLAY_MODE == "VIRT":
Display.init(Display.VIRT, width=DISPLAY_WIDTH, height=DISPLAY_HEIGHT,
fps=60)
elif DISPLAY_MODE == "LCD":
Display.init(Display.ST7701, width=DISPLAY_WIDTH, height=DISPLAY_HEIGHT,
to_ide=True)
def process_circles(img, circles):
"""处理检测到的圆形 / Process detected circles"""
print("【圆形信息 / Circle Statistics Start】")
for i, circle in enumerate(circles):
```

### 第4页

```
print(f"发生错误 / Error occurred: {e}")
finally:
# 清理资源 / Cleanup resources
if 'sensor' in locals() and isinstance(sensor, Sensor):
sensor.stop()
Display.deinit()
os.exitpoint(os.EXITPOINT_ENABLE_SLEEP)
time.sleep_ms(100)
MediaManager.deinit()
if __name__ == "__main__":
main()
支持两种显示模式：虚拟显示器(VIRT, 1920x1080)和LCD屏幕(640x480)
根据选择的显示模式设置相应的显示分辨率
核心功能函数
init_sensor(): 初始化摄像头传感器，设置图像分辨率和格式
init_display(): 根据显示模式初始化显示设备
process_circles(): 处理检测到的圆形，在图像上绘制并输出信息
持续捕获图像
在图像中检测圆形
在检测到的圆形位置绘制蓝色圆圈
```

*(第5页无文字)*



# ===== 追加: AI 应用文档 =====


## AI字符识别

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\08.数字识别\\AI字符识别\\AI字符识别.pdf'


## 人脸追踪

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\09.人脸检测\\人脸追踪\\人脸追踪.pdf'


## 目标追踪

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\10.tracking\\目标追踪\\目标追踪.pdf'


## AI手势识别

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\11.AI\\AI手势识别\\AI手势识别.pdf'


## AI口罩检测

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\12.AI_expand\\AI口罩检测\\AI口罩检测.pdf'


## AI眼球追踪

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\12.AI_expand\\AI眼球追踪\\AI眼球追踪.pdf'


## AI光照检测

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\12.AI_expand\\AI光照检测\\AI光照检测.pdf'


## AI笑脸检测

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\12.AI_expand\\AI笑脸检测\\AI笑脸检测.pdf'


## AI身份证识别

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\12.AI_expand\\AI身份证识别\\AI身份证识别.pdf'


## AI_OCR_字符识别

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\12.AI_expand\\OCR\\AI_OCR_字符识别.pdf'




## LVGL

**页数:** 995

### 第1页

```
LVGL Documentation 8.3
LVGL community
May 06, 2024
```

### 第2页

```
CONTENTS
1 Introduction 2
1.1 Keyfeatures . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 2
1.2 Requirements . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
1.3 License . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
1.4 Repositorylayout . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
1.5 Releasepolicy. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
1.6 FAQ . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4
2 Examples 8
2.1 Getstarted . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8
2.2 Styles . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 13
2.3 Animations . . . . . . . . . . . . . . . . . . . . 
```

### 第3页

```
5.6 Layers. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 378
5.7 Events. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 380
5.8 Inputdevices . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 388
5.9 Displays . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 398
5.10 Colors . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 404
5.11 Fonts . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 413
5.12 Images . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 420
5.13 Filesystem . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 433
5.14 Animations . . . . . . . . . . . . . . . . . . . . . . . . . . .
```

### 第4页

```
11.5 v8.3.73May2023 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 902
11.6 v8.3.63April2023 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 903
11.7 v8.3.57February2023 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 904
11.8 v8.3.415December2022 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 904
11.9 v8.3.306October2022 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 905
11.10 v8.3.227September2022 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 905
11.11 v8.3.125July2022 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 906
11.12 v8.3.06July2022 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 907
11.13 v8.2.031January2022 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
```

### 第5页

```
LVGLDocumentation8.3
PDFversion: LVGL.pdf
CONTENTS 1
```


## 绘制圆形

**页数:** 3

### 第1页

```
API 文档
draw_circle
例程运行效果
本节我们介绍绘制线条的draw_circle()方法
API 文档
draw_circle
image.draw_circle(x, y, radius[, color[, thickness=1[, fill=False]]])
在图像上绘制一个圆形。参数可以分别传入 x, y, radius，也可以作为元组 (x, y, radius) 一起
color: 表示颜色的 RGB888 元组，适用于灰度或 RGB565 图像，默认为白色。对于灰度图像，还
可以传递像素值（范围 0-255）；对于 RGB565 图像，可以传递字节翻转的 RGB565 值。
thickness: 控制圆形边框的像素宽度，默认为 1。
fill: 设置为 True 时，将填充圆形内部，默认为 False。
该方法返回图像对象，允许通过链式调用其他方法。
# Import required modules
# 导入所需的模块
```

### 第2页

```
# Create main background image with white color
# 创建白色背景的主图像
img = image.Image(DISPLAY_WIDTH, DISPLAY_HEIGHT, image.ARGB8888)
img.clear()
img.draw_rectangle(0, 0, DISPLAY_WIDTH, DISPLAY_HEIGHT,color=
(255,255,255),fill=True)
# Initialize display with ST7701 driver
# 使用ST7701驱动初始化显示器
Display.init(Display.ST7701, width = DISPLAY_WIDTH, height = DISPLAY_HEIGHT,
to_ide = True)
# Initialize media manager
# 初始化媒体管理器
MediaManager.init()
img.draw_circle(320, 240, 150, color=(50, 50, 50), thickness=8) # 外圈
img.draw_circle(320, 240, 130, color=(80, 80, 80), thickness=5) # 内圈
```

### 第3页

```
# Cleanup and deinitialize display
# 清理并反初始化显示器
Display.deinit()
os.exitpoint(os.EXITPOINT_ENABLE_SLEEP)
time.sleep_ms(100)
# Release media resources
# 释放媒体资源
MediaManager.deinit()
if __name__ == "__main__":
# Enable exit points and run display test
# 启用退出点并运行显示测试
os.exitpoint(os.EXITPOINT_ENABLE)
display_test()
例程运行效果
可以看到，我们在屏幕的中心用圆形绘制了一个类似于“机械轴承”或者“车轮”的图形
```


## 绘制矩形

**页数:** 3

### 第1页

```
API 文档
draw_rectangle
例程运行效果
本节我们介绍绘制线条的draw_rectangle()方法
API 文档
draw_rectangle
image.draw_rectangle(x, y, w, h[, color[, thickness=1[, fill=False]]])
在图像上绘制一个矩形。可以分别传入参数 x, y, w, h，也可以作为元组 (x, y, w, h) 一起传
color: 表示颜色的 RGB888 元组，适用于灰度或 RGB565 图像，默认为白色。对于灰度图像，还
可以传递像素值（范围 0-255）；对于 RGB565 图像，可以传递字节翻转的 RGB565 值。
thickness: 控制矩形边框的像素宽度，默认为 1。
fill: 设置为 True 时，将填充矩形内部，默认为 False。
该方法返回图像对象，允许通过链式调用其他方法。
不支持压缩图像和 Bayer 格式图像。
# Import required modules
```

### 第2页

```
# Create main background image with white color
# 创建白色背景的主图像
img = image.Image(DISPLAY_WIDTH, DISPLAY_HEIGHT, image.ARGB8888)
img.clear()
img.draw_rectangle(0, 0, DISPLAY_WIDTH, DISPLAY_HEIGHT,color=
(255,255,255),fill=True)
# Initialize display with ST7701 driver
# 使用ST7701驱动初始化显示器
Display.init(Display.ST7701, width = DISPLAY_WIDTH, height = DISPLAY_HEIGHT,
to_ide = True)
# Initialize media manager
# 初始化媒体管理器
MediaManager.init()
# 主要的装饰性矩形图案 - 居中调整
# 使用不同深浅的天蓝色营造层次感
```

### 第3页

```
except BaseException as e:
print(f"Exception {e}")
# Cleanup and deinitialize display
# 清理并反初始化显示器
Display.deinit()
os.exitpoint(os.EXITPOINT_ENABLE_SLEEP)
time.sleep_ms(100)
# Release media resources
# 释放媒体资源
MediaManager.deinit()
if __name__ == "__main__":
# Enable exit points and run display test
# 启用退出点并运行显示测试
os.exitpoint(os.EXITPOINT_ENABLE)
display_test()
```


## 绘制椭圆

**页数:** 3

### 第1页

```
例程运行效果
本节我们介绍绘制椭圆的draw_ellipse()方法
draw_ellipse函数可实现在图像上绘制一个椭圆。
image.draw_ellipse(cx, cy, rx, ry, color, thickness=1)
cx, cy：椭圆中心的坐标。
rx, ry：椭圆的半径（x轴和y轴方向）。
color：椭圆的颜色。
thickness：椭圆边框的厚度（默认为1）。
详情请参考OpenMV的官方文档
# Import required modules
# 导入所需的模块
import time, os, urandom, sys, math
# Import display and media related modules
# 导入显示和媒体相关模块
from media.display import *
```

### 第2页

```
img.clear()
img.draw_rectangle(0, 0, DISPLAY_WIDTH, DISPLAY_HEIGHT,color=
(255,255,255),fill=True)
# Initialize display with ST7701 driver
# 使用ST7701驱动初始化显示器
Display.init(Display.ST7701, width = DISPLAY_WIDTH, height = DISPLAY_HEIGHT,
to_ide = True)
# Initialize media manager
# 初始化媒体管理器
MediaManager.init()
for i in range(10):
x = randint(0, 2 * img.width()) - img.width() // 2
y = randint(0, 2 * img.height()) - img.height() // 2
rx = randint(0, max(img.height(), img.width()) // 2)
ry = randint(0, max(img.height(), img.width()) // 2)
```


## 绘制箭头

**页数:** 3

### 第1页

```
API 文档
例程运行效果
本节我们介绍绘制线条的draw_arrow()方法
API 文档
image.draw_arrow(x0, y0, x1, y1[, color[, thickness=1]])
在图像上绘制从 (x0, y0) 到 (x1, y1) 的箭头。参数可以分别传入 x0, y0, x1, y1，也可以作为
元组 (x0, y0, x1, y1) 一起传递。
color: 表示颜色的 RGB888 元组，适用于灰度或 RGB565 图像，默认为白色。对于灰度图像，还
可以传递像素值（范围 0-255）；对于 RGB565 图像，可以传递字节翻转的 RGB565 值。
thickness: 控制箭头线条的像素宽度，默认为 1。
该方法返回图像对象，允许通过链式调用其他方法。
不支持压缩图像和 Bayer 格式图像。
# Import required modules
# 导入所需的模块
import time, os, urandom, sys, math
```

### 第2页

```
# 创建白色背景的主图像
img = image.Image(DISPLAY_WIDTH, DISPLAY_HEIGHT, image.ARGB8888)
img.clear()
img.draw_rectangle(0, 0, DISPLAY_WIDTH, DISPLAY_HEIGHT,color=
(255,255,255),fill=True)
# Initialize display with ST7701 driver
# 使用ST7701驱动初始化显示器
Display.init(Display.ST7701, width = DISPLAY_WIDTH, height = DISPLAY_HEIGHT,
to_ide = True)
# Initialize media manager
# 初始化媒体管理器
MediaManager.init()
# 中央主要箭头，象征前进方向
img.draw_arrow(320, 200, 400, 200, color=(0, 191, 255), thickness=5) #
# 辅助箭头，增加层次感
```

### 第3页

```
except BaseException as e:
print(f"Exception {e}")
# Cleanup and deinitialize display
# 清理并反初始化显示器
Display.deinit()
os.exitpoint(os.EXITPOINT_ENABLE_SLEEP)
time.sleep_ms(100)
# Release media resources
# 释放媒体资源
MediaManager.deinit()
if __name__ == "__main__":
# Enable exit points and run display test
# 启用退出点并运行显示测试
os.exitpoint(os.EXITPOINT_ENABLE)
display_test()
```


## 绘制十字准心

**页数:** 3

### 第1页

```
绘制十字准心
绘制十字准心
API 文档
例程运行效果
本节我们介绍绘制十字准心的draw_cross()方法
API 文档
image.draw_cross(x, y[, color[, size=5[, thickness=1]]])
在图像上绘制一个十字标记。参数可以分别传入 x, y，也可以作为元组 (x, y) 一起传递。
color: 表示颜色的 RGB888 元组，适用于灰度或 RGB565 图像，默认为白色。对于灰度图像，还
可以传递像素值（范围 0-255）；对于 RGB565 图像，可以传递字节翻转的 RGB565 值。
size: 控制十字标记的大小，默认为 5。
thickness: 控制十字线条的像素宽度，默认为 1。
该方法返回图像对象，允许通过链式调用其他方法。
不支持压缩图像和 Bayer 格式图像。
# Import required modules
```

### 第2页

```
img = image.Image(DISPLAY_WIDTH, DISPLAY_HEIGHT, image.ARGB8888)
img.clear()
img.draw_rectangle(0, 0, DISPLAY_WIDTH, DISPLAY_HEIGHT,color=
(255,255,255),fill=True)
# Initialize display with ST7701 driver
# 使用ST7701驱动初始化显示器
Display.init(Display.ST7701, width = DISPLAY_WIDTH, height = DISPLAY_HEIGHT,
to_ide = True)
# Initialize media manager
# 初始化媒体管理器
MediaManager.init()
# 中心大十字 - 坐标调整为居中
img.draw_cross(320, 240, color=(0, 191, 255), size=40, thickness=3)
# 内圈小十字环绕 - 坐标调整为居中
for i in range(8):
```

### 第3页

```
MediaManager.deinit()
if __name__ == "__main__":
# Enable exit points and run display test
# 启用退出点并运行显示测试
os.exitpoint(os.EXITPOINT_ENABLE)
display_test()
例程运行效果
可以看到，我们在屏幕的中心使用不同大小和不同色调的十字准心来构建一个放射状绘制了一个图形
```


## 绘制文字

**页数:** 3

### 第1页

```
API 文档
draw_string_advanced
draw_string
例程运行效果
本节我们介绍绘制文字的draw_string_advanced方法
API 文档
【推荐使用】
draw_string_advanced
增强版 draw_string，支持中文显示，并允许用户通过 font 参数自定义字体。
image.draw_string_advanced(x, y, char_size, str, [color, font])
【不推荐使用】
draw_string
image.draw_string(x, y, text[, color[, scale=1[, x_spacing=0[, y_spacing=0[,
mono_space=True]]]]])
从图像的 (x, y) 位置开始绘制 8x10 大小的文本。参数可以分别传入 x, y，也可以作为元组 (x,
```

### 第2页

```
# Import required modules
# 导入所需的模块
import time, os, urandom, sys, math
# Import display and media related modules
# 导入显示和媒体相关模块
from media.display import *
from media.media import *
# Define display resolution constants
# 定义显示分辨率常量
DISPLAY_WIDTH = 640
DISPLAY_HEIGHT = 480
def display_test():
Function to test display functionality
测试显示功能的函数
# Create main background image with white color
```

### 第3页

```
# 释放媒体资源
MediaManager.deinit()
if __name__ == "__main__":
# Enable exit points and run display test
# 启用退出点并运行显示测试
os.exitpoint(os.EXITPOINT_ENABLE)
display_test()
例程运行效果
可以看到，我们在屏幕的中心用直线绘制了一个“Hello World”和“你好，世界！”的字符串
```


## 绘制关键点

**页数:** 5

### 第1页

```
什么是关键点？
API 文档
例程运行效果
本节我们介绍绘制关键点的draw_keypoints方法
代码位于 [源码汇总 / 03.Drawing / 07.keypoints_drawing.py]
什么是关键点？
这里的关键点（keypoints）是指图像中的特征点，通常是图像中比较显著或者独特的点，具体来说：
特征点的特性：
这些点通常是图像中的角点、边缘交叉点等具有显著特征的位置
它们在图像的不同视角下都容易被识别
这些点的周围像素值变化较大，使其具有独特性
实际应用中的关键点可能是：
纹理丰富区域的特征点
图案中的显著交叉点
物体轮廓上的重要点
```

### 第2页

```
roi 是感兴趣区域的矩形元组 (x, y, w, h)。若未指定，默认 ROI 为整个图像。操作范围仅限
于该区域内的像素。
threshold 控制提取关键点的数量（取值范围为 0-255）。对于默认的 AGAST 角点检测器，该值
应设为约 20；对于 FAST 角点检测器，该值应设为约 60 至 80。阈值越低，提取的角点越多。
normalized 是布尔值。若为 True，则在多分辨率下关闭关键点提取。若您不关心处理扩展问
题，且希望算法运行更快，则将其设置为 True。
scale_factor 是一个大于 1.0 的浮点数。较高的比例因子运行速度较快，但图像匹配效果相对较
差。理想值介于 1.35 和 1.5 之间。
max_keypoints 是关键点对象能够容纳的最大关键点数量。若关键点对象过大导致内存问题，请
适当降低该值。
corner_detector 是提取关键点所使用的角点检测器算法。可选值为 image.CORNER_FAST 或
image.CORNER_AGAST。FAST 角点检测器速度较快，但准确度较低。
注意： 此方法仅支持灰度图像。
image.draw_keypoints(keypoints[, color[, size=10[, thickness=1[, fill=False]]]])
在图像上绘制特征点。
```

### 第3页

```
# Configure channel 1 output format to 640x480 RGB565
# 配置通道1输出格式为640x480 RGB565
sensor.set_framesize(width=640, height=480, chn=CAM_CHN_ID_1)
sensor.set_pixformat(Sensor.RGB565, chn=CAM_CHN_ID_1)
sensor.set_framesize(width=640, height=480, chn=CAM_CHN_ID_0)
sensor.set_pixformat(Sensor.GRAYSCALE, chn=CAM_CHN_ID_0)
return sensor
def main():
Main function to run camera preview
运行摄像头预览的主函数
sensor = None
roi = (220, 140, 200, 200) # 从(110,70)开始，宽高都是100像素
# Initialize camera sensor
# 初始化摄像头传感器
sensor = init_sensor()
```

### 第4页

```
size=8, # 特征点大小
thickness=4, # 线条粗细
fill=True # 填充特征点
# Display captured frame
# 显示捕获的帧
Display.show_image(img)
except KeyboardInterrupt:
print("User interrupted the program")
print("用户中断了程序")
except Exception as e:
print(f"An error occurred: {str(e)}")
print(f"发生错误: {str(e)}")
finally:
# Cleanup section
# 清理部分
```


## 圆形检测

**页数:** 5

### 第1页

```
例程实验效果简介
圆形检测函数
find_rects
例程实验效果简介
本节例程代码位于：【源码汇总 / 04.Detecting / 03.find_circles.py】
我们用CanMV IDE打开例程代码，将K230用usb连接到电脑上
点击CanMV IDE左下角的运行按钮，
将K230的摄像头对准线段
可以看到屏幕上会标记出画面中的圆形（如果没有屏幕就看帧缓冲区）
【K230识别结果】
```

### 第2页

```
本节我们要用的的外设主要是摄像头模块
线段检测由 K230中的 find_circles() 方法实现，该方法属于image模块
import time, os, sys
from media.sensor import *
from media.display import *
from media.media import *
# 设置图像捕获分辨率 / Set picture capture resolution
PICTURE_WIDTH = 400
PICTURE_HEIGHT = 240
# 显示模式："VIRT"用于无屏幕情况，"LCD"用于有屏幕情况
# Display mode: "VIRT" for virtual display, "LCD" for physical screen
DISPLAY_MODE = "LCD"
# 根据显示模式设置显示分辨率 / Set display resolution based on mode
if DISPLAY_MODE == "VIRT":
# 虚拟显示器模式(1920x1080) / Virtual display mode
```

### 第3页

```
def init_sensor():
"""初始化传感器 / Initialize sensor"""
sensor = Sensor(id=2)
sensor.reset()
sensor.set_framesize(width=PICTURE_WIDTH, height=PICTURE_HEIGHT,
chn=CAM_CHN_ID_0)
sensor.set_pixformat(Sensor.RGB565, chn=CAM_CHN_ID_0)
return sensor
def init_display():
"""初始化显示器 / Initialize display"""
if DISPLAY_MODE == "VIRT":
Display.init(Display.VIRT, width=DISPLAY_WIDTH, height=DISPLAY_HEIGHT,
fps=60)
elif DISPLAY_MODE == "LCD":
Display.init(Display.ST7701, width=DISPLAY_WIDTH, height=DISPLAY_HEIGHT,
```

### 第4页

```
print(f"发生错误 / Error occurred: {e}")
finally:
# 清理资源 / Cleanup resources
if 'sensor' in locals() and isinstance(sensor, Sensor):
sensor.stop()
Display.deinit()
os.exitpoint(os.EXITPOINT_ENABLE_SLEEP)
time.sleep_ms(100)
MediaManager.deinit()
if __name__ == "__main__":
main()
支持两种显示模式：虚拟显示器(VIRT, 1920x1080)和LCD屏幕(640x480)
根据选择的显示模式设置相应的显示分辨率
核心功能函数
init_sensor(): 初始化摄像头传感器，设置图像分辨率和格式
```


## AI字符识别

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\08.数字识别\\AI字符识别\\AI字符识别.pdf'





## AI人脸检测

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\11.AI\\1.人脸检测\\人脸检测\\人脸检测.pdf'


## AI人脸关键点

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\11.AI\\3.人脸关键点\\人脸关键点\\人脸关键点.pdf'


## AI手势识别

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\11.AI\\4.手势识别\\手势识别\\手势识别.pdf'


## AI目标检测

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\11.AI\\5.目标检测\\目标检测\\目标检测.pdf'


## AI人体关键点

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\11.AI\\6.人体关键点\\人体关键点\\人体关键点.pdf'


## AI跌倒检测

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\11.AI\\7.跌倒检测\\跌倒检测\\跌倒检测.pdf'


## AI手掌识别

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\11.AI\\8.手掌识别\\手掌识别\\手掌识别.pdf'


## AI微笑检测

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\12.AI_expand\\1-微笑检测\\微笑检测.pdf'


## AI身份证识别

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\12.AI_expand\\2-身份证识别\\身份证识别.pdf'


## AI-OCR识别

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\12.AI_expand\\3-OCR识别\\OCR字符识别.pdf'


## AI光照检测

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\12.AI_expand\\4-光照检测\\光照检测.pdf'


## AI眼球追踪

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\12.AI_expand\\5-眼球追踪\\眼球追踪.pdf'


## AI口罩检测

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\12.AI_expand\\6-口罩检测\\口罩检测.pdf'


## 目标追踪

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\10.目标追踪\\目标追踪\\目标追踪.pdf'




---
## 补充内容



共 3 个 PDF


## AI字符识别

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\08.数字识别\\AI字符识别\\AI字符识别.pdf'


## AI手势识别

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\09.人脸检测\\AI手势识别\\AI手势识别.pdf'


## 目标追踪

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\10.追踪\\10.目标追踪\\目标追踪.pdf'




共 38 个 PDF


## 06.CV_lite图像处理专题\1.cv_lite 简介\1.cv_lite 简介.pdf

**页数:** 2

### 第1页

```
cv_lite 简介
cv_lite 简介
什么是CV_Lite库
为什么要用CV_Lite库
什么是CV_Lite库
cv_lite 模块是针对某些特定任务在底层基于 OpenCV 实现的轻量图像处理模块，提供了一些常见任
务的加速版本方法，作为 openmv 的 image模块中方法的补充。需要注意的是，它并不是opencv库，
仅提供部分任务的加速版本。
为什么要用CV_Lite库
K230中默认使用的是基于openmv的图像处理库。使用openmv的图像处理库并不能发挥出K230芯片强
大的处理性能。而使用cv_lite库，能实现更高帧率、更好效果的检测。下面是一些常见功能的帧率对比
注：数据来源于嘉楠科技官方文档
```

### 第2页

```
除上述优化外，cv_lite还增加了使用软件处理实现对RGB888图像的形态学操作、白平衡、曝光调整和
RGB888图像直方图统计的接口：
任务 输入分辨率 cv_lite处理帧率（fps）
腐蚀 480x640 90
膨胀 480x640 32
开运算 480x640 31
闭运算 480x640 32
形态学梯度 480x640 12
顶帽变换 480x640 12
黑帽变换 480x640 12
灰度世界白平衡 480x640 47
白色patch白平衡 480x640 22
```


## 06.CV_lite图像处理专题\10.边缘识别-彩色图\10.边缘识别-彩色图.pdf

**页数:** 3

### 第1页

```
RGB888 边缘检测
RGB888 边缘检测
设置图像尺寸
初始化摄像头（RGB888 格式）
初始化显示模块
初始化媒体管理器并启动摄像头
设置边缘检测参数
图像处理与边缘检测
参数调整说明
运行本节例程代码 [源码汇总/17.cv_lite/8.rgb888_find_edges.py]
本节我们将结合 cv_lite 扩展模块在嵌入式设备上实现 RGB888 格式的边缘检测（Canny 算法）。
注：本节和上一节的实现效果一致，但是实际上调用的边缘检测API不同。本节使用的算法支持传
```

### 第2页

```
import time, os, sys, gc
from machine import Pin
from media.sensor import * # 导入摄像头接口 / Camera interface
from media.display import * # 导入显示接口 / Display interface
from media.media import * # 导入媒体资源管理器 / Media manager
import _thread
import cv_lite # 导入 cv_lite 扩展模块 / cv_lite extension
import ulab.numpy as np # MicroPython 类 NumPy 库
设置图像尺寸
image_shape = [480, 640] # 高 x 宽 / Height x Width
定义图像的分辨率为 480x640（高度 x 宽度），后续会根据此尺寸初始化摄像头和显示模块。
初始化摄像头（RGB888 格式）
```

### 第3页

```
clock：用于计算帧率。
图像处理与边缘检测
while True:
clock.tick()
# 拍摄一帧图像 / Capture a frame
img = sensor.snapshot()
img_np = img.to_numpy_ref() # 获取 RGB888 ndarray 引用
# 调用 cv_lite 扩展的边缘检测函数，返回灰度边缘图 ndarray
edge_np = cv_lite.rgb888_find_edges(image_shape, img_np, threshold1,
threshold2)
# 构造灰度图像对象用于显示
img_out = image.Image(image_shape[1], image_shape[0], image.GRAYSCALE,
```


## 06.CV_lite图像处理专题\11.矩形识别-灰度图\11.矩形识别-灰度图.pdf

**页数:** 4

### 第1页

```
矩形检测-灰度图
矩形检测-灰度图
设置图像尺寸
初始化摄像头（灰度图模式）
初始化显示模块
初始化媒体管理器并启动摄像头
可选增益设置（亮度/对比度调节）
设置矩形检测参数
图像处理与矩形检测
参数调整说明
运行本节例程代码 [源码汇总/17.cv_lite/9.grayscale_find_rectangle.py]
本节我们将结合 cv_lite 扩展模块在嵌入式设备上实现灰度图矩形检测。
```

### 第2页

```
设置图像尺寸
image_shape = [480, 640] # 高 x 宽 / Height x Width
定义图像的分辨率为 480x640（高度 x 宽度），后续会根据此尺寸初始化摄像头和显示模块。
初始化摄像头（灰度图模式）
sensor = Sensor(id=2, width=1280, height=960, fps=90)
sensor.reset()
sensor.set_framesize(width=image_shape[1], height=image_shape[0])
sensor.set_pixformat(Sensor.GRAYSCALE) # 灰度图格式 / Grayscale format
初始化摄像头，设置分辨率为 1280x960，帧率为 90 FPS。
将输出帧大小调整为 640x480，并设置为灰度图模式（单通道图像，节省内存和计算资源，适合矩
初始化显示模块
Display.init(Display.ST7701, width=image_shape[1], height=image_shape[0],
```

### 第3页

```
canny_thresh2：Canny 边缘检测的高阈值，用于控制强边缘的检测，值越大检测到的边缘越
approx_epsilon：多边形拟合精度比例，值越小拟合越精确，但计算量增加。
area_min_ratio：最小面积比例，相对于图像总面积，用于过滤过小的矩形。
max_angle_cos：最大角度余弦，值越小检测的形状越接近矩形（用于判断是否为矩形）。
gaussian_blur_size：高斯模糊核尺寸，用于图像预处理，减少噪声影响，必须为奇数。
clock：用于计算帧率。
图像处理与矩形检测
while True:
clock.tick()
# 拍摄一帧图像 / Capture a frame
img = sensor.snapshot()
img_np = img.to_numpy_ref()
```

### 第4页

```
sensor.stop()
Display.deinit()
os.exitpoint(os.EXITPOINT_ENABLE_SLEEP)
time.sleep_ms(100)
MediaManager.deinit()
参数调整说明
canny_thresh1：低阈值，值越小能检测到更多弱边缘，但可能引入噪声；建议从 50 开始调
canny_thresh2：高阈值，值越大检测到的强边缘越少，适合噪声较多的环境；增加此值可减少
approx_epsilon：多边形拟合精度比例，值越小拟合越精确，但计算量增加；建议根据图像复杂
area_min_ratio：最小面积比例，值越大过滤掉的矩形越多，适合忽略小目标；根据目标大小调
max_angle_cos：最大角度余弦，值越小检测的形状越接近矩形，适合严格筛选矩形；建议从
0.3 开始调整。
```


## 06.CV_lite图像处理专题\12.矩形识别-彩色图\12.矩形识别-彩色图.pdf

**页数:** 4

### 第1页

```
矩形识别-彩色图
矩形识别-彩色图
设置图像尺寸
初始化摄像头（RGB888 格式）
初始化显示模块
初始化媒体管理器并启动摄像头
设置矩形检测参数
图像处理与矩形检测
参数调整说明
运行本节例程代码 [源码汇总/17.cv_lite/8.rgb888_find_rectangles.py]
本节我们将结合 cv_lite 扩展模块在嵌入式设备上实现 RGB888 格式的矩形检测。
```

### 第2页

```
import time, os, sys, gc
from machine import Pin
from media.sensor import * # 摄像头接口 / Camera interface
from media.display import * # 显示接口 / Display interface
from media.media import * # 媒体资源管理器 / Media manager
import _thread
import cv_lite # cv_lite扩展模块 / cv_lite extension module
import ulab.numpy as np
设置图像尺寸
image_shape = [480, 640] # 高 x 宽 / Height x Width
定义图像的分辨率为 480x640（高度 x 宽度），后续会根据此尺寸初始化摄像头和显示模块。
初始化摄像头（RGB888 格式）
```

### 第3页

```
canny_thresh1 = 50 # Canny 边缘检测低阈值 / Canny edge low threshold
canny_thresh2 = 150 # Canny 边缘检测高阈值 / Canny edge high threshold
approx_epsilon = 0.04 # 多边形拟合精度（比例） / Polygon approximation
precision (ratio)
area_min_ratio = 0.001 # 最小面积比例（0~1） / Minimum area ratio (0~1)
max_angle_cos = 0.5 # 最大角余弦（值越小越接近矩形） / Max cosine of angle
(smaller closer to rectangle)
gaussian_blur_size = 5 # 高斯模糊核大小（奇数） / Gaussian blur kernel size
(odd number)
clock = time.clock() # 启动帧率计时器 / Start FPS timer
canny_thresh1：Canny 边缘检测的低阈值，用于控制弱边缘的检测。
canny_thresh2：Canny 边缘检测的高阈值，用于控制强边缘的检测，值越大检测到的边缘越
```

### 第4页

```
del img_np
del img
# 进行垃圾回收 / Perform garbage collection
gc.collect()
# 打印当前帧率和检测到的矩形数量 / Print current FPS and number of detected
rectangles
print("fps:", clock.fps())
图像捕获：通过 sensor.snapshot() 获取一帧图像，并通过 to_numpy_ref() 将其转换为
NumPy 数组引用。
矩形检测：调用 cv_lite.rgb888_find_rectangles() 函数进行矩形检测，返回检测到的矩形
信息列表（每个矩形占用 4 个元素：[x, y, w, h]，即左上角坐标、宽度和高度）。
绘制矩形：遍历检测到的每个矩形，在图像上绘制一个红色矩形轮廓（color=(255, 0, 0)）标
```


## 06.CV_lite图像处理专题\13.矩形识别结合角点识别-灰度图\13.矩形识别结合角点识别-灰度图.pdf

**页数:** 5

### 第1页

```
图像灰度图矩形检测
图像灰度图矩形检测
什么是图像灰度图矩形检测
设置图像尺寸
初始化摄像头（灰度图格式）
初始化显示模块
初始化媒体管理器并启动摄像头
设置摄像头增益（亮度/对比度调节）
设置帧率计时器
设置矩形检测参数
图像处理与矩形检测
参数调整说明
```

### 第2页

```
什么是图像灰度图矩形检测
图像灰度图矩形检测是一种计算机视觉技术，用于在灰度图像中识别和定位矩形形状的对象。相比彩色
图像，灰度图像仅包含亮度信息，这简化了处理过程，减少了计算量。检测过程通常基于边缘检测和轮
廓分析，通过一系列图像处理步骤（如模糊、边缘提取、轮廓拟合等）来找到符合矩形特征的区域。本
代码中使用 cv_lite 模块实现了灰度图像的矩形检测，并返回矩形的位置、大小以及四个角点的坐
操作原理：灰度图像矩形检测包括以下步骤：
1. 预处理：对灰度图像进行高斯模糊以减少噪声干扰。
2. 边缘检测：使用 Canny 边缘检测算法提取图像中的边缘，基于两个阈值（低阈值和高阈值）
来确定强边缘和弱边缘。
3. 轮廓提取：从边缘图像中提取轮廓，并对轮廓进行多边形拟合，筛选出接近矩形的形状。
4. 矩形筛选：根据面积比例、角度余弦等条件进一步筛选出符合矩形特征的轮廓，并计算矩形的
边界框和角点坐标。
```

### 第3页

```
将输出帧大小调整为 640x480，并设置为灰度图格式（单通道图像，适合快速处理和边缘检测）。
初始化显示模块
Display.init(Display.ST7701, width=image_shape[1], height=image_shape[0],
to_ide=True, quality=50)
初始化显示模块，使用 ST7701 驱动芯片，分辨率与图像尺寸一致。to_ide=True 表示图像会同时传输
到 IDE 进行虚拟显示，quality=50 设置图像传输质量。
初始化媒体管理器并启动摄像头
MediaManager.init()
sensor.run()
初始化媒体资源管理器，并启动摄像头开始捕获图像流。
设置摄像头增益（亮度/对比度调节）
gain = k_sensor_gain()
```

### 第4页

```
图像处理与矩形检测
while True:
clock.tick()
# 拍摄一帧图像 / Capture a frame
img = sensor.snapshot()
img_np = img.to_numpy_ref()
# 调用底层矩形检测函数
# 返回格式：[[x0, y0, w0, h0, c1.x, c1.y, c2.x, c2.y, c3.x, c3.y, c4,x, c4.y],
[x1, y1, w1, h1,c1.x, c1.y, c2.x, c2.y, c3.x, c3.y, c4,x, c4.y], ...]
rects = cv_lite.grayscale_find_rectangles_with_corners(
image_shape, img_np,
canny_thresh1, canny_thresh2,
```


## 06.CV_lite图像处理专题\14.矩形识别结合角点识别-彩色图\14.矩形识别结合角点识别-彩色图.pdf

**页数:** 5

### 第1页

```
图像矩形检测
图像矩形检测
什么是图像矩形检测
设置图像尺寸
初始化摄像头（RGB888 格式）
初始化显示模块
初始化媒体管理器并启动摄像头
设置摄像头增益（亮度/对比度调节）
设置帧率计时器
设置矩形检测参数
图像处理与矩形检测
参数调整说明
```

### 第2页

```
什么是图像矩形检测
图像矩形检测是一种计算机视觉技术，用于在图像中识别和定位矩形形状的对象。矩形检测通常基于边
缘检测和轮廓分析，通过一系列图像处理步骤（如模糊、边缘提取、轮廓拟合等）来找到符合矩形特征
的区域。本代码中使用 cv_lite 模块实现了矩形检测，并返回矩形的位置、大小以及四个角点的坐
操作原理：矩形检测通常包括以下步骤：
1. 预处理：对图像进行高斯模糊以减少噪声干扰。
2. 边缘检测：使用 Canny 边缘检测算法提取图像中的边缘，基于两个阈值（低阈值和高阈值）
来确定强边缘和弱边缘。
3. 轮廓提取：从边缘图像中提取轮廓，并对轮廓进行多边形拟合，筛选出接近矩形的形状。
4. 矩形筛选：根据面积比例、角度余弦等条件进一步筛选出符合矩形特征的轮廓，并计算矩形的
边界框和角点坐标。
5. 结果返回：返回矩形的位置（x, y）、大小（宽度、高度）以及四个角点的坐标。
```

### 第3页

```
初始化显示模块
Display.init(Display.ST7701, width=image_shape[1], height=image_shape[0],
to_ide=True, quality=50)
初始化显示模块，使用 ST7701 驱动芯片，分辨率与图像尺寸一致。to_ide=True 表示图像会同时传输
到 IDE 进行虚拟显示，quality=50 设置图像传输质量。
初始化媒体管理器并启动摄像头
MediaManager.init()
sensor.run()
初始化媒体资源管理器，并启动摄像头开始捕获图像流。
设置摄像头增益（亮度/对比度调节）
gain = k_sensor_gain()
gain.gain[0] = 20
```

### 第4页

```
图像处理与矩形检测
while True:
clock.tick()
# 拍摄一帧图像 / Capture a frame
img = sensor.snapshot()
img_np = img.to_numpy_ref()
# 调用底层矩形检测函数
# 返回格式：[[x0, y0, w0, h0, c1.x, c1.y, c2.x, c2.y, c3.x, c3.y, c4,x, c4.y],
[x1, y1, w1, h1,c1.x, c1.y, c2.x, c2.y, c3.x, c3.y, c4,x, c4.y], ...]
rects = cv_lite.rgb888_find_rectangles_with_corners(
image_shape, img_np,
canny_thresh1, canny_thresh2,
```


## 06.CV_lite图像处理专题\15.图像二值化-灰度图\15.图像二值化-灰度图.pdf

**页数:** 3

### 第1页

```
图像二值化-灰度图
图像二值化-灰度图
设置图像尺寸
初始化摄像头（灰度模式）
初始化显示模块
初始化媒体管理器并启动摄像头
设置二值化参数
图像处理与二值化
参数调整说明
运行本节例程代码 [源码汇总/17.cv_lite/13.grayscale_threshold_binary.py]
本节我们将结合 cv_lite 扩展模块在嵌入式设备上实现灰度图二值化处理。
```

### 第2页

```
import time, os, sys, gc
from machine import Pin
from media.sensor import * # 摄像头接口 / Camera interface
from media.display import * # 显示接口 / Display interface
from media.media import * # 媒体资源管理器 / Media manager
import _thread
import cv_lite # cv_lite 扩展模块（包含二值化接口）
import ulab.numpy as np # MicroPython 的类 NumPy 库
设置图像尺寸
image_shape = [480, 640] # 高 x 宽 / Height x Width
定义图像的分辨率为 480x640（高度 x 宽度），后续会根据此尺寸初始化摄像头和显示模块。
初始化摄像头（灰度模式）
```

### 第3页

```
clock：用于计算帧率。
图像处理与二值化
while True:
clock.tick()
# 拍摄一帧图像 / Capture a frame
img = sensor.snapshot()
img_np = img.to_numpy_ref() # 获取 ndarray 引用 / Get ndarray reference
# 调用 cv_lite 扩展进行二值化处理
# 返回二值化后的灰度图 ndarray / Returns binary image ndarray
binary_np = cv_lite.grayscale_threshold_binary(image_shape, img_np, thresh,
maxval)
# 构造用于显示的灰度图像对象 / Wrap ndarray as grayscale image for display
```


## 06.CV_lite图像处理专题\16.图像二值化-彩色图\16.图像二值化-彩色图.pdf

**页数:** 3

### 第1页

```
图像二值化-彩色图
图像二值化-彩色图
设置图像尺寸
初始化摄像头（RGB888 格式）
初始化显示模块
初始化媒体管理器并启动摄像头
设置二值化参数
图像处理与二值化
参数调整说明
运行本节例程代码 [源码汇总/17.cv_lite/14.rgb888_threshold_binary.py]
本节我们将结合 cv_lite 扩展模块在嵌入式设备上实现 RGB888 格式的二值化处理。
```

### 第2页

```
import time, os, sys, gc
from machine import Pin
from media.sensor import * # 摄像头接口 / Camera interface
from media.display import * # 显示接口 / Display interface
from media.media import * # 媒体资源管理器 / Media manager
import _thread
import cv_lite # cv_lite扩展模块（内含二值化接口）/ cv_lite extension
with binary threshold
import ulab.numpy as np
设置图像尺寸
image_shape = [480, 640] # 高 x 宽 / Height x Width
定义图像的分辨率为 480x640（高度 x 宽度），后续会根据此尺寸初始化摄像头和显示模块。
```

### 第3页

```
clock：用于计算帧率。
图像处理与二值化
while True:
clock.tick()
# 拍摄一帧图像 / Capture a frame
img = sensor.snapshot()
img_np = img.to_numpy_ref()
# 调用二值化接口（返回 ndarray）/ Call binary threshold function (returns
ndarray)
binary_np = cv_lite.rgb888_threshold_binary(image_shape, img_np, thresh,
maxval)
# 构造灰度图像用于显示 / Construct grayscale image for display
```


## 06.CV_lite图像处理专题\17.曝光调节\17.曝光调节.pdf

**页数:** 4

### 第1页

```
RGB888 曝光增益调节
RGB888 曝光增益调节
设置图像尺寸
初始化摄像头（RGB888 格式）
初始化显示模块
初始化媒体管理器并启动摄像头
设置传感器模拟增益（可选）
设置曝光增益参数
图像处理与曝光调节
参数调整说明
运行本节例程代码 [源码汇总/17.cv_lite/15.rgb888_adjust_exposure.py]
本节我们将结合 cv_lite 扩展模块在嵌入式设备上实现 RGB888 格式的曝光增益调节。
```

### 第2页

```
import time, os, sys, gc
from machine import Pin
from media.sensor import * # 摄像头接口 / Camera interface
from media.display import * # 显示接口 / Display interface
from media.media import * # 媒体资源管理器 / Media manager
import _thread
import cv_lite # AI CV 扩展模块（包含曝光调节接口）/ AI CV extension
with exposure support
import ulab.numpy as np # ulab 数组库（用于图像数据处理）/ NumPy-like ndarray
for MicroPython
设置图像尺寸
image_shape = [480, 640] # 高 x 宽 / Height x Width
```

### 第3页

```
初始化摄像头，设置分辨率为 1280x960，帧率为 90 FPS。
将输出帧大小调整为 640x480，并设置为 RGB888 格式（三通道彩色图像，适合处理彩色图像的
曝光调节）。
初始化显示模块
Display.init(Display.VIRT, width=image_shape[1], height=image_shape[0],
to_ide=True, quality=50)
初始化显示模块，使用虚拟显示模式（Display.VIRT），分辨率与图像尺寸一致。to_ide=True 表
示图像会同时传输到 IDE 进行虚拟显示，quality=50 设置图像传输质量。
此处不会显示在K230的屏幕上，如果想显示在K230屏幕上，请将第一个参数修改为
Display.ST7701
初始化媒体管理器并启动摄像头
MediaManager.init()
```

### 第4页

```
exposure_gain
# 包装图像用于显示 / Wrap processed image for display
img_out = image.Image(image_shape[1], image_shape[0], image.RGB888,
alloc=image.ALLOC_REF, data=exposed_np)
# 显示图像 / Show image
Display.show_image(img_out)
# 回收内存并输出帧率 / Cleanup memory and show FPS
gc.collect()
print("adjust exposure:", clock.fps())
图像捕获：通过 sensor.snapshot() 获取一帧图像，并通过 to_numpy_ref() 将其转换为
NumPy 数组引用。
曝光调节：调用 cv_lite.rgb888_adjust_exposure_fast() 函数进行曝光增益调节，返回调整
```


## 06.CV_lite图像处理专题\18.图像黑帽运算\18.图像黑帽运算.pdf

**页数:** 4

### 第1页

```
图像黑帽运算
图像黑帽运算
什么是图像的黑帽运算
设置图像尺寸
初始化摄像头（RGB888 格式）
初始化显示模块
初始化媒体管理器并启动摄像头
设置黑帽运算参数
图像处理与黑帽运算
参数调整说明
运行本节例程代码 [源码汇总/17.cv_lite/16.rgb888_blackhat.py]
本节我们将结合 cv_lite 扩展模块在嵌入式设备上实现 RGB888 格式的图像黑帽运算。
```

### 第2页

```
增强图像中的暗纹理或边缘。
在目标检测中用于分离小尺寸的暗目标。
在实际应用中，黑帽运算的参数（如卷积核大小和迭代次数）会影响检测的细节范围和效果，而二值化
阈值则决定了结果图像中哪些区域被认为是“暗区域”。
import time, os, gc
from machine import Pin
from media.sensor import * # 摄像头接口 / Camera interface
from media.display import * # 显示接口 / Display interface
from media.media import * # 媒体资源管理器 / Media manager
import cv_lite # cv_lite 扩展模块（含黑帽操作）/ AI CV extension
(Black-Hat function)
import ulab.numpy as np # NumPy-like ndarray for MicroPython
```

### 第3页

```
设置黑帽运算参数
kernel_size = 3 # 卷积核尺寸（建议为奇数）/ Kernel size (recommended odd)
iterations = 1 # 运算迭代次数 / Number of morphological passes
threshold_value = 100 # 二值化阈值（0=使用 Otsu 自动阈值）/ Threshold for
binarization (0 = Otsu)
clock = time.clock() # 启动帧率计时器 / Start FPS timer
kernel_size：卷积核尺寸，用于形态学操作（膨胀和腐蚀），建议为奇数，值越大处理范围越
大，影响检测细节的大小。
iterations：运算迭代次数，表示形态学操作的重复次数，值越大效果越显著，但计算量增加。
threshold_value：二值化阈值，用于将处理后的图像转换为二值图像，值为 0 时使用 Otsu 自
动阈值算法。
clock：用于计算帧率。
```

### 第4页

```
sensor.stop() # 停止摄像头 / Stop sensor
Display.deinit() # 关闭显示输出 / Deinit display
os.exitpoint(os.EXITPOINT_ENABLE_SLEEP) # 设置退出点 / Safe exit point
time.sleep_ms(100) # 稍作延迟 / Short delay
MediaManager.deinit() # 释放媒体资源 / Release media manager
参数调整说明
kernel_size：卷积核尺寸，值越大处理的区域范围越大，适合检测较大的暗细节；建议使用奇
数（如 3、5、7），从 3 开始测试。
iterations：运算迭代次数，值越大形态学操作效果越明显，但计算量增加；建议从 1 开始，根
据需求逐步增加。
threshold_value：二值化阈值，值越高需要更亮的像素才能被保留，值为 0 时使用 Otsu 自动
阈值；建议根据图像亮度从 50 到 150 测试，或设置为 0 使用自动阈值。
```


## 06.CV_lite图像处理专题\19.图像颜色直方图\19.图像颜色直方图.pdf

**页数:** 4

### 第1页

```
图像颜色直方图
图像颜色直方图
什么是图像直方图
设置图像尺寸
初始化摄像头（RGB888 格式）
初始化显示模块
初始化媒体管理器并启动摄像头
图像处理与直方图计算
参数调整说明
运行本节例程代码 [源码汇总/17.cv_lite/19.rgb888_calc_histogram.py]
本节我们将结合 cv_lite 扩展模块在嵌入式设备上实现 RGB888 格式的图像直方图计算。
什么是图像直方图
```

### 第2页

```
对于RGB888图像，直方图是一个3通道数组（每个通道256个bins），分别统计R、G、B通道
的像素分布。
遍历图像像素，统计每个像素值在每个通道的计数。
结果是一个形状为3x256的数组（例如，hist[0]为B通道，hist[1]为G通道，hist[2]为R通
分析图像特性：帮助评估图像的亮度（直方图偏向左侧表示暗，偏向右侧表示亮）、对比度
（分布均匀表示高对比度）。
图像增强：基于直方图进行直方图均衡化，以改善图像质量。
在该代码中：计算直方图后，提取每个通道的最大值索引（即像素值频率最高的bin），用于
监测图像的颜色分布或异常。
直方图是图像处理的基础工具，常用于预处理阶段，如自动曝光调整或目标检测。
import time, os, sys, gc
from machine import Pin
```

### 第3页

```
初始化显示模块
Display.init(Display.ST7701, width=image_shape[1], height=image_shape[0],
to_ide=True, quality=100)
初始化显示模块，使用 ST7701 驱动芯片，分辨率与图像尺寸一致。to_ide=True 表示图像会同时传输
到 IDE 进行虚拟显示，quality=100 设置图像传输质量为最高。
初始化媒体管理器并启动摄像头
MediaManager.init()
sensor.run()
初始化媒体资源管理器，并启动摄像头开始捕获图像流。
图像处理与直方图计算
clock = time.clock()
count = 0
```

### 第4页

```
图像捕获：通过 sensor.snapshot() 获取一帧图像，并通过 to_numpy_ref() 将其转换为
NumPy 数组引用。
直方图计算：调用 cv_lite.rgb888_calc_histogram() 函数计算图像的RGB直方图，返回一个
形状为3x256的数组（每个通道的256个bins）。
数据分析：每30帧，使用 np.argmax() 找到每个通道直方图的最大值索引（即频率最高的像素
值），并打印输出。
显示和输出：显示原始图像，打印当前帧率，并进行垃圾回收以管理内存。
sensor.stop()
Display.deinit()
os.exitpoint(os.EXITPOINT_ENABLE_SLEEP)
time.sleep_ms(100)
MediaManager.deinit()
```


## 06.CV_lite图像处理专题\2.cv_lite API参考手册\2.cv_lite API参考手册.pdf

**页数:** 29

### 第1页

```
cv_lite API参考手册
本手册来源为嘉楠科技官网，为方便大家查询，在此备份。由于版本迭代等原因，手册内的API不
保证完全可用。所有经过我们测试的、确定可用的API方法，将以教程的形式，出现在本章的后续
cv_lite API参考手册
API 介绍
grayscale_find_blobs
rgb888_find_blobs
grayscale_find_circles
rgb888_find_circles
grayscale_find_rectangles
rgb888_find_rectangles
grayscale_find_edges
```

### 第2页

```
import cv_lite
image_shape = [480,640] # 高，宽
threshold = [230, 255] # 二值化阈值范围（亮区域）/ Threshold range for binarization
min_area = 10 # 最小目标面积 / Minimum area to keep
kernel_size = 1 # 腐蚀核大小（可用于降噪）/ Erosion kernel size
img = sensor.snapshot()
img_np = img.to_numpy_ref() # 获取图像数据引用
# 执行灰度图二值连通域检测
blobs = cv_lite.grayscale_find_blobs(image_shape, img_np,threshold[0],
threshold[1],min_area, kernel_size)
参数名称 描述 输入 / 输出 说明
image_shape 图像形状，list类型，顺序为[高，宽]，如[480,640] 输入
```

### 第3页

```
img = sensor.snapshot()
img_np = img.to_numpy_ref() # 获取 RGB888 ndarray 引用
# 调用 cv_lite 扩展进行色块检测，返回 [x, y, w, h, ...] 列表
blobs = cv_lite.rgb888_find_blobs(image_shape, img_np, threshold, min_area,
kernel_size)
输入 / 输 说
参数名称 描述
image_shape 图像形状，list类型，顺序为[高，宽]，如[480,640] 输入
img_np 图像数据引用，ulab.numpy.ndarray类型 输入
二值化阈值范围，list类型，包括R、G、B三个通道的阈
threshold 输入
min_area 最小区域面积，int类型 输入
```

### 第4页

```
# 检测圆形 / Detect circles using Hough Transform
# 返回格式：[x1, y1, r1, x2, y2, r2, ...]
circles = cv_lite.grayscale_find_circles(image_shape, img_np,dp, minDist,param1,
param2,
minRadius, maxRadius)
参数名称 描述 输入 / 输出 说明
image_shape 图像形状，list类型，顺序为[高，宽]，如[480,640] 输入
img_np 图像数据引用，ulab.numpy.ndarray类型 输入
dp 累加器分辨率比，float类型 输入
minDist 圆心最小距离，int类型 输入
param1 Canny 高阈值，int类型 输入
param2 累加器阈值，int类型 输入
```


## 06.CV_lite图像处理专题\20.图像闭运算\20.图像闭运算.pdf

**页数:** 4

### 第1页

```
什么是图像闭运算
设置图像尺寸
初始化摄像头（RGB888 格式）
初始化显示模块
初始化媒体管理器并启动摄像头
设置闭操作参数
图像处理与闭运算
参数调整说明
运行本节例程代码 [源码汇总/17.cv_lite/14.rgb888_close.py]
本节我们将结合 cv_lite 扩展模块在嵌入式设备上实现 RGB888 格式的图像闭运算处理。
```

### 第2页

```
什么是图像闭运算
图像闭运算（Closing）是一种形态学图像处理操作，用于去除图像中的小黑洞（噪声）或连接断开的区
域，同时保持图像的整体形状不变。它是膨胀（Dilation）和腐蚀（Erosion）操作的组合，具体顺序为
先膨胀后腐蚀。
膨胀（Dilation）：该操作通过将图像中的白色像素（前景）向周围扩展，填充小孔洞、桥接断开
的部分，并增强对象的边界。数学上，它使用一个卷积核（通常是矩形或十字形）扫描图像，如果
卷积核内有至少一个白色像素，则将中心像素设置为白色。
腐蚀（Erosion）：该操作通过缩小白色区域，移除图像边缘的噪声或细小结构。它要求卷积核内
所有像素均为白色时，才将中心像素设置为白色，从而“侵蚀”掉小的孤立白色区域。
闭运算的效果：闭运算 = 膨胀（原图像） + 腐蚀（膨胀结果）。这使得图像能够去除细小的黑色噪
声，同时连接相邻的白色区域。闭运算常用于处理二值图像或在预处理阶段增强对象的连通性，例
如在目标检测中去除噪声或在医学图像中填充空洞。
```

### 第3页

```
初始化显示模块
Display.init(Display.ST7701, width=image_shape[1], height=image_shape[0],
to_ide=True)
初始化显示模块，使用 ST7701 驱动芯片，分辨率与图像尺寸一致。to_ide=True 表示图像会同时传输
到 IDE 进行虚拟显示。
初始化媒体管理器并启动摄像头
MediaManager.init()
sensor.run()
初始化媒体资源管理器，并启动摄像头开始捕获图像流。
设置闭操作参数
kernel_size = 3 # 卷积核尺寸（建议为奇数）/ Kernel size (recommended odd)
iterations = 1 # 操作迭代次数 / Number of morphological passes
```

### 第4页

```
Display.show_image(img_out)
# 清理内存并输出帧率 / Cleanup and print FPS
gc.collect()
print("close fps:", clock.fps())
图像捕获：通过 sensor.snapshot() 获取一帧图像，并通过 to_numpy_ref() 将其转换为
NumPy 数组引用。
闭运算处理：调用 cv_lite.rgb888_close() 函数执行闭运算，返回处理后的图像 NumPy 数
图像包装和显示：将处理结果包装为灰度图像对象，并显示到屏幕或 IDE 虚拟窗口。
内存管理和帧率输出：调用 gc.collect() 清理内存，并通过 clock.fps() 打印当前帧率。
sensor.stop() # 停止摄像头 / Stop sensor
Display.deinit() # 关闭显示输出 / Deinitialize display
os.exitpoint(os.EXITPOINT_ENABLE_SLEEP) # 设置退出点 / Set safe exit point
```


## 06.CV_lite图像处理专题\21.图像膨胀\21.图像膨胀.pdf

**页数:** 4

### 第1页

```
图像膨胀测试
图像膨胀测试
什么是图像膨胀
设置图像尺寸
初始化摄像头（RGB888 格式）
初始化显示模块
初始化媒体管理器并启动摄像头
设置膨胀操作参数
图像处理与膨胀运算
参数调整说明
运行本节例程代码 [源码汇总/17.cv_lite/19.rgb888_dilate.py]
本节我们将结合 cv_lite 扩展模块在嵌入式设备上实现 RGB888 格式的图像膨胀处理。
```

### 第2页

```
什么是图像膨胀
图像膨胀（Dilation）是一种形态学图像处理操作，用于扩大图像中的白色区域（前景），从而填充小孔
洞、连接断开的区域或增强对象的边界。膨胀操作是形态学处理的基础操作之一，常用于二值图像或灰
操作原理：膨胀使用一个结构元素（通常称为卷积核或内核），在图像上滑动。如果内核覆盖区域
内至少有一个像素是白色（或高值），则将内核中心位置的像素设置为白色（或最大值）。这导致
白色区域向外扩展，边界变粗，小孔洞被填充。
效果：膨胀操作可以使图像中的白色对象变大，连接相邻但断开的区域，并去除小的黑色噪声（如
小黑点）。在实际应用中，膨胀常用于增强连通性、填充空隙或作为其他复杂形态学操作（如闭运
算）的基础。
应用场景：膨胀操作在图像预处理中非常常见，例如在目标检测中用于连接断开的边缘，在医学图
像处理中用于填充小空洞，或在字符识别中用于增强文字的连续性。
在膨胀操作中，卷积核的大小和迭代次数会显著影响结果：较大的核和更多的迭代次数会导致更显著的
```

### 第3页

```
初始化显示模块
Display.init(Display.ST7701, width=image_shape[1], height=image_shape[0],
to_ide=True)
初始化显示模块，使用 ST7701 驱动芯片，分辨率与图像尺寸一致。to_ide=True 表示图像会同时传输
到 IDE 进行虚拟显示。
初始化媒体管理器并启动摄像头
MediaManager.init()
sensor.run()
初始化媒体资源管理器，并启动摄像头开始捕获图像流。
设置膨胀操作参数
kernel_size = 3 # 卷积核尺寸 / Kernel size (推荐为奇数，但部分实现支持偶数)
iterations = 1 # 膨胀迭代次数 / Number of dilation passes
```

### 第4页

```
# 显示膨胀处理结果 / Show dilated image
Display.show_image(img_out)
# 清理内存并输出帧率 / Cleanup and print FPS
gc.collect()
print("dilate fps:", clock.fps())
图像捕获：通过 sensor.snapshot() 获取一帧图像，并通过 to_numpy_ref() 将其转换为
NumPy 数组引用。
膨胀运算处理：调用 cv_lite.rgb888_dilate() 函数执行膨胀操作（内部先将RGB图像转换为
灰度图像），返回处理后的图像 NumPy 数组。
图像包装和显示：将处理结果包装为灰度图像对象，并显示到屏幕或 IDE 虚拟窗口。
内存管理和帧率输出：调用 gc.collect() 清理内存，并通过 clock.fps() 打印当前帧率。
sensor.stop()
```


## 06.CV_lite图像处理专题\22.图像腐蚀\22.图像腐蚀.pdf

**页数:** 4

### 第1页

```
图像腐蚀测试
图像腐蚀测试
什么是图像腐蚀
设置图像尺寸
初始化摄像头（RGB888 格式）
初始化显示模块
初始化媒体管理器并启动摄像头
设置腐蚀操作参数
图像处理与腐蚀运算
参数调整说明
运行本节例程代码 [源码汇总/17.cv_lite/16.rgb888_erode.py]
本节我们将结合 cv_lite 扩展模块在K230上实现 RGB888 格式的图像腐蚀处理。
```

### 第2页

```
什么是图像腐蚀
图像腐蚀（Erosion）是一种形态学图像处理操作，用于缩小图像中的白色区域（前景），从而去除小的
白色噪声、分离相连的对象或细化对象的边界。腐蚀操作是形态学处理的基础操作之一，常用于二值图
像或灰度图像。
操作原理：腐蚀使用一个结构元素（通常称为卷积核或内核），在图像上滑动。只有当内核覆盖区
域内的所有像素都是白色（或高值）时，才将内核中心位置的像素设置为白色（或最大值）。这导
致白色区域向内收缩，边界变细，小的白色孤立区域被移除。
效果：腐蚀操作可以使图像中的白色对象变小，去除小的白色噪声（如小白点），并分离相邻但连
接的区域。在实际应用中，腐蚀常用于去除噪声、分离对象或作为其他复杂形态学操作（如开运
算）的基础。
应用场景：腐蚀操作在图像预处理中非常常见，例如在目标检测中用于分离粘连的对象，在医学图
像处理中用于去除小噪声点，或在字符识别中用于细化文字线条。
```

### 第3页

```
初始化显示模块
Display.init(Display.ST7701, width=image_shape[1], height=image_shape[0],
to_ide=True, quality=50)
初始化显示模块，使用 ST7701 驱动芯片，分辨率与图像尺寸一致。to_ide=True 表示图像会同时传输
到 IDE 进行虚拟显示，quality=50 设置图像传输质量。
初始化媒体管理器并启动摄像头
MediaManager.init()
sensor.run()
初始化媒体资源管理器，并启动摄像头开始捕获图像流。
设置腐蚀操作参数
kernel_size = 3 # 卷积核尺寸（必须为奇数，如 3, 5, 7）/ Kernel size (must be
iterations = 1 # 腐蚀迭代次数 / Number of erosion passes
```

### 第4页

```
# 显示腐蚀后的图像 / Show eroded image
Display.show_image(img_out)
# 清理内存并打印帧率 / Cleanup and print FPS
gc.collect()
print("erode fps:", clock.fps())
图像捕获：通过 sensor.snapshot() 获取一帧图像，并通过 to_numpy_ref() 将其转换为
NumPy 数组引用。
腐蚀运算处理：调用 cv_lite.rgb888_erode() 函数执行腐蚀操作（内部先将RGB图像转换为灰
度图像），返回处理后的图像 NumPy 数组。
图像包装和显示：将处理结果包装为灰度图像对象，并显示到屏幕或 IDE 虚拟窗口。
内存管理和帧率输出：调用 gc.collect() 清理内存，并通过 clock.fps() 打印当前帧率。
sensor.stop()
```


## 06.CV_lite图像处理专题\23.高斯模糊\23.高斯模糊.pdf

**页数:** 4

### 第1页

```
什么是图像高斯滤波
设置图像尺寸
初始化摄像头（RGB888 格式）
初始化显示模块
初始化媒体管理器并启动摄像头
设置高斯滤波参数
图像处理与高斯滤波
参数调整说明
运行本节例程代码 [源码汇总/17.cv_lite/17.rgb888_gaussian_blur.py]
本节我们将结合 cv_lite 扩展模块在嵌入式设备上实现 RGB888 格式的图像高斯滤波处理。
```

### 第2页

```
什么是图像高斯滤波
图像高斯滤波（Gaussian Blur）是一种常用的图像平滑技术，用于减少图像中的噪声并模糊细节。它基
于高斯分布（正态分布）设计滤波核，通过对图像进行卷积操作来实现平滑效果。高斯滤波在图像处理
中广泛应用，特别是在预处理阶段。
操作原理：高斯滤波使用一个基于高斯分布的卷积核（或称权重矩阵），对图像中的每个像素及其
周围像素进行加权平均。核的中心具有最高的权重，权重随着距离中心增加而逐渐减小（符合正态
分布）。这种加权平均使得像素值变化更平滑，细节被模糊，噪声被抑制。
效果：高斯滤波能够有效去除图像中的高频噪声（如随机噪点），同时保留图像的低频信息（如整
体结构和大的边缘）。与均值滤波相比，高斯滤波更自然，因为它更接近人眼的视觉感知，不会引
入明显的方块状伪影。
应用场景：高斯滤波常用于图像去噪、边缘检测前的预处理（减少噪声对边缘检测的干扰）、图像
降采样（防止混叠）以及特效处理（如背景虚化）。
```

### 第3页

```
初始化显示模块
Display.init(Display.ST7701, width=image_shape[1], height=image_shape[0],
to_ide=True, quality=100)
初始化显示模块，使用 ST7701 驱动芯片，分辨率与图像尺寸一致。to_ide=True 表示图像会同时传输
到 IDE 进行虚拟显示，quality=100 设置图像传输质量为最高。
初始化媒体管理器并启动摄像头
MediaManager.init()
sensor.run()
初始化媒体资源管理器，并启动摄像头开始捕获图像流。
设置高斯滤波参数
kernel_size = 21
clock = time.clock() # 启动帧率计时器 / Start FPS timer
```

### 第4页

```
高斯滤波处理：调用 cv_lite.rgb888_gaussian_blur_fast() 函数执行高斯滤波操作，返回处
理后的图像 NumPy 数组。
图像包装和显示：将处理结果包装为 RGB888 格式图像对象，并显示到屏幕或 IDE 虚拟窗口。
内存管理和帧率输出：调用 gc.collect() 清理内存，并通过 clock.fps() 打印当前帧率。
sensor.stop()
Display.deinit()
os.exitpoint(os.EXITPOINT_ENABLE_SLEEP)
time.sleep_ms(100)
MediaManager.deinit()
参数调整说明
kernel_size：高斯滤波的卷积核尺寸，值越大模糊效果越强，适合处理更高水平的噪声或需要
更平滑的图像；必须使用奇数（如 3、5、7等），建议从 3 或 5 开始测试，逐步增加到 21 这样的
```


## 06.CV_lite图像处理专题\24.梯度变换\24.梯度变换.pdf

**页数:** 4

### 第1页

```
什么是图像梯度
设置图像尺寸
初始化摄像头（RGB888 格式）
初始化显示模块
初始化媒体管理器并启动摄像头
设置梯度操作参数
图像处理与梯度运算
参数调整说明
运行本节例程代码 [源码汇总/17.cv_lite/18.rgb888_gradient.py]
本节我们将结合 cv_lite 扩展模块在嵌入式设备上实现 RGB888 格式的图像梯度处理。
什么是图像梯度
图像梯度（Morphological Gradient）是一种形态学图像处理操作，用于提取图像中对象的边界或边缘
```

### 第2页

```
在梯度操作中，卷积核的大小和迭代次数会显著影响结果：较大的核和更多的迭代次数会导致更宽的边
界区域。此外，二值化阈值（如果有）会决定哪些像素被视为前景（白色）或背景（黑色）。
import time, os, gc
from machine import Pin
from media.sensor import * # 摄像头接口 / Camera interface
from media.display import * # 显示接口 / Display interface
from media.media import * # 媒体资源管理器 / Media manager
import cv_lite # AI CV扩展模块 / AI CV extension module
import ulab.numpy as np
设置图像尺寸
image_shape = [480, 640]
定义图像的分辨率为 480x640（高度 x 宽度），后续会根据此尺寸初始化摄像头和显示模块。
```

### 第3页

```
kernel_size = 3 # 卷积核尺寸（建议奇数）/ Kernel size (recommended odd)
iterations = 1 # 形态学迭代次数 / Morphology iterations
threshold_value = 150 # 二值化阈值（0=使用 Otsu 自动阈值）/ Threshold value (0=use
clock = time.clock() # 启动帧率计时器 / Start FPS timer
kernel_size：卷积核尺寸，用于梯度操作（膨胀和腐蚀），建议为奇数，值越大边界区域越
iterations：梯度操作的迭代次数，值越大边界效果越显著，但计算量增加。
threshold_value：二值化阈值，用于在梯度操作前或后处理图像，值为 0 时使用 Otsu 自动阈
clock：用于计算帧率。
图像处理与梯度运算
while True:
clock.tick()
# 获取图像并转为 ndarray / Capture image and convert to ndarray
```

### 第4页

```
参数调整说明
kernel_size：卷积核尺寸，值越大提取的边界区域越宽，适合处理较大的对象或需要更明显的
边缘；建议使用奇数（如 3、5、7），从 3 开始测试以平衡细节和边界宽度。
iterations：迭代次数，值越大梯度效果（边界宽度）越强，但可能导致过度强调边界并丢失细
节；建议从 1 开始，根据图像特性逐步增加。
threshold_value：二值化阈值，值越高需要更亮的像素才能被视为前景，值为 0 时使用 Otsu
自动阈值；建议根据图像亮度从 50 到 150 测试，或设置为 0 以自动适应。
```


## 06.CV_lite图像处理专题\25.均值模糊\25.均值模糊.pdf

**页数:** 4

### 第1页

```
什么是图像均值模糊滤波
设置图像尺寸
初始化摄像头（RGB888 格式）
初始化显示模块
初始化媒体管理器并启动摄像头
设置均值模糊参数
图像处理与均值模糊滤波
参数调整说明
运行本节例程代码 [源码汇总/17.cv_lite/23.rgb888_mean_blur.py]
本节我们将结合 cv_lite 扩展模块在嵌入式设备上实现 RGB888 格式的图像均值模糊滤波处理。
什么是图像均值模糊滤波
图像均值模糊滤波（Mean Blur）是一种简单的图像平滑技术，用于减少图像中的噪声并模糊细节。它
```

### 第2页

```
在均值模糊中，卷积核的大小（必须为奇数）会显著影响结果：较大的核会导致更强的模糊效果，但计
算量也会增加，同时可能丢失更多细节。
import time, os, sys, gc
from machine import Pin
from media.sensor import * # 摄像头接口 / Camera interface
from media.display import * # 显示接口 / Display interface
from media.media import * # 媒体资源管理器 / Media manager
import _thread
import cv_lite # cv_lite扩展模块 / cv_lite extension (includes
mean_blur API)
import ulab.numpy as np # ulab 数组模块 / NumPy-like ndarray for MicroPython
设置图像尺寸
```

### 第3页

```
设置均值模糊参数
kernel_size = 3
clock = time.clock() # 启动帧率计时器 / Start FPS timer
kernel_size：均值模糊的卷积核尺寸，必须为奇数（如 3、5、7等），值越大模糊效果越强，
但计算量增加。本代码中设置为 3，属于较小的核，适合轻度平滑和去噪。
clock：用于计算帧率。
图像处理与均值模糊滤波
while True:
clock.tick() # 开始计时 / Start timing
# 拍摄一帧图像 / Capture a frame
img = sensor.snapshot()
img_np = img.to_numpy_ref() # 获取 RGB888 图像引用 / Get RGB888 ndarray (HWC)
```

### 第4页

```
参数调整说明
kernel_size：均值模糊的卷积核尺寸，值越大模糊效果越强，适合处理更高水平的噪声或需要
更平滑的图像；必须使用奇数（如 3、5、7等），建议从 3 开始测试，逐步增加到 7 或 9 这样的较
大值以观察效果和性能影响。较大的核会显著增加计算量，可能降低帧率。
```


## 06.CV_lite图像处理专题\26.图像开运算\26.图像开运算.pdf

**页数:** 4

### 第1页

```
图像开运算测试
图像开运算测试
什么是图像开运算
设置图像尺寸
初始化摄像头（RGB888 格式）
初始化显示模块
初始化媒体管理器并启动摄像头
设置开运算参数
图像处理与开运算
参数调整说明
运行本节例程代码 [源码汇总/17.cv_lite/24.rgb888_open.py]
本节我们将结合 cv_lite 扩展模块在嵌入式设备上实现 RGB888 格式的图像开运算处理。
```

### 第2页

```
应用场景：开运算在图像预处理中非常常见，例如在目标检测中用于去除小的噪声点，在医学图像
处理中用于清理背景干扰，或在字符识别中用于分离粘连的字符。
在开运算中，卷积核的大小和迭代次数会显著影响结果：较大的核和更多的迭代次数会导致更强的去噪
效果，但可能丢失部分细节。此外，二值化阈值（如果有）会决定哪些像素被视为前景（白色）或背景
import time, os, gc
from machine import Pin
from media.sensor import * # 摄像头接口 / Camera interface
from media.display import * # 显示接口 / Display interface
from media.media import * # 媒体资源管理器 / Media manager
import cv_lite # cv_lite 扩展模块（含开操作）/ AI CV extension (open
function)
import ulab.numpy as np # NumPy-like ndarray for MicroPython
```

### 第3页

```
设置开运算参数
kernel_size = 3 # 卷积核尺寸（应为奇数）/ Kernel size (should be odd)
iterations = 1 # 操作迭代次数 / Number of morphological passes
threshold_value = 100 # 二值化阈值（0=使用 Otsu 自动阈值）/ Threshold for
binarization (0 = Otsu)
clock = time.clock() # 启动帧率计时器 / Start FPS timer
kernel_size：卷积核尺寸，用于开运算（先腐蚀后膨胀），建议为奇数，值越大去噪范围越
iterations：开运算的迭代次数，值越大去噪和平滑效果越显著，但计算量增加。
threshold_value：二值化阈值，用于在开运算前或后处理图像，值为 0 时使用 Otsu 自动阈值
clock：用于计算帧率。
图像处理与开运算
while True:
```

### 第4页

```
sensor.stop()
Display.deinit()
os.exitpoint(os.EXITPOINT_ENABLE_SLEEP)
time.sleep_ms(100)
MediaManager.deinit()
参数调整说明
kernel_size：卷积核尺寸，值越大去噪的区域范围越大，适合去除较大的白色噪声或平滑更大
的边界；建议使用奇数（如 3、5、7），从 3 开始测试以平衡去噪效果和细节保留。
iterations：迭代次数，值越大开运算效果越强，但可能导致过度平滑和细节丢失；建议从 1 开
始，根据图像特性逐步增加。
threshold_value：二值化阈值，值越高需要更亮的像素才能被视为前景，值为 0 时使用 Otsu
自动阈值；建议根据图像亮度从 50 到 150 测试，或设置为 0 以自动适应。
```


## 06.CV_lite图像处理专题\27.图像顶帽运算\27.图像顶帽运算.pdf

**页数:** 4

### 第1页

```
图像顶帽操作测试
图像顶帽操作测试
什么是图像顶帽操作
设置图像尺寸
初始化摄像头（RGB888 格式）
初始化显示模块
初始化媒体管理器并启动摄像头
设置帧率计时器
设置顶帽操作参数
图像处理与顶帽操作
参数调整说明
运行本节例程代码 [源码汇总/17.cv_lite/22.rgb888_tophat.py]
```

### 第2页

```
其他形态学操作不同，顶帽更侧重于亮度增强。
应用场景：顶帽操作常用于图像增强、去除噪声、文本提取（如OCR前处理）、医学图像处理（如
突出血管或病变）和工业检测（如检测表面缺陷）。在嵌入式设备上，由于计算量相对较低，它适
合实时处理。
在顶帽操作中，卷积核的大小和迭代次数会影响结果：较大的核和迭代次数会增强全局平滑效果，但可
能丢失细微细节；二值化阈值用于后续处理，以进一步优化结果。
import time, os, gc
from machine import Pin
from media.sensor import * # 摄像头接口 / Camera interface
from media.display import * # 显示接口 / Display interface
from media.media import * # 媒体资源管理器 / Media manager
import cv_lite # cv_lite 扩展模块（含顶帽操作）/ AI CV extension (Top-
```

### 第3页

```
设置帧率计时器
clock = time.clock() # 启动帧率计时器 / Start FPS timer
初始化帧率计时器，用于计算和显示每秒处理的帧数（FPS）。
设置顶帽操作参数
kernel_size = 3 # 卷积核尺寸（建议为奇数）/ Kernel size (recommended odd)
iterations = 1 # 运算迭代次数 / Number of morphological passes
threshold_value = 100 # 二值化阈值（0=使用 Otsu 自动阈值）/ Threshold for
binarization (0 = Otsu)
kernel_size：卷积核尺寸，用于顶帽操作中的开运算，建议为奇数，值越大处理范围越大。
iterations：形态学操作的迭代次数，值越大增强效果更明显，但计算量增加。
threshold_value：二值化阈值，用于处理结果，值为 0 时使用 Otsu 自动阈值算法。
图像处理与顶帽操作
```

### 第4页

```
sensor.stop() # 停止摄像头 / Stop sensor
Display.deinit() # 关闭显示输出 / Deinit display
os.exitpoint(os.EXITPOINT_ENABLE_SLEEP) # 设置退出点 / Safe exit point
time.sleep_ms(100) # 稍作延迟 / Short delay
MediaManager.deinit() # 释放媒体资源 / Release media manager
参数调整说明
kernel_size：卷积核尺寸，值越大（如 3-7）处理范围更广，适合去除更大范围的背景噪声，
但可能模糊细节；建议使用奇数，从 3 开始测试。
iterations：迭代次数，值越大（如 1-3）增强顶帽效果，但增加计算量和风险丢失边缘；建议
从 1 开始，根据图像复杂度调整。
threshold_value：二值化阈值，值越高（如 50-150）要求像素更亮才能被保留，值为 0 时使
用 Otsu 自动阈值；建议根据图像亮度测试，或设置为 0 以自动适应。
```


## 06.CV_lite图像处理专题\28.pnp测距\28.pnp测距.pdf

**页数:** 5

### 第1页

```
什么是图像彩色块检测与距离估计
设置图像尺寸
初始化摄像头（RGB888 格式）
初始化显示模块
初始化媒体管理器并启动摄像头
设置色块检测参数
设置相机内参和畸变系数
设置帧率计时器
图像处理与彩色块检测及距离估计
参数调整说明
运行本节例程代码 [源码汇总/17.cv_lite/23.rgb888_find_blobs_and_distance.py]
本节我们将结合 cv_lite 扩展模块在嵌入式设备上实现 RGB888 格式的图像彩色块检测，并使用 PnP
```

### 第2页

```
什么是图像彩色块检测与距离估计
图像彩色块检测是一种计算机视觉技术，用于识别图像中特定颜色的区域（称为色块），并通过进一步
计算估算这些色块在真实世界中的距离。彩色块检测基于颜色阈值分割图像，而距离估计则利用相机标
定参数和物体实际尺寸来计算深度信息。
彩色块检测：首先通过预定义的颜色阈值（例如 RGB 范围）对图像进行分割，提取符合条件
的像素区域。随后，使用形态学操作（如腐蚀和膨胀）来优化检测结果，过滤噪声并连接相邻
区域。检测结果通常返回色块的边界框（x, y, 宽度, 高度）。
距离估计：基于 PnP（Perspective-n-Point）算法，利用相机内参矩阵（camera_matrix）
和畸变系数（dist_coeffs）来估计物体在三维空间中的位置。结合已知的物体实际尺寸（如色
块的真实宽度和高度），通过三角测量计算距离。公式涉及投影几何和逆透视变换。
效果：该操作可以实时检测图像中的特定颜色物体，并在图像上绘制边界框并显示估算距离，适用
于需要快速定位和量测的场景。检测精度受颜色阈值、图像质量和相机标定影响。
```

### 第3页

```
将输出帧大小调整为 640x480，并设置为 RGB888 格式（三通道彩色图像，适合处理彩色块检
初始化显示模块
Display.init(Display.VIRT, width=image_shape[1], height=image_shape[0],
to_ide=True, quality=50)
初始化显示模块，使用虚拟显示驱动（Display.VIRT），分辨率与图像尺寸一致。to_ide=True 表示图
像会同时传输到 IDE 进行虚拟显示，quality=50 设置图像传输质量。
初始化媒体管理器并启动摄像头
MediaManager.init()
sensor.run() # 启动摄像头采集 / Start capturing
初始化媒体资源管理器，并启动摄像头开始捕获图像流。
设置色块检测参数
threshold = [123, 145, 48, 79, 44, 73] # 颜色阈值 [Rmin, Rmax, Gmin, Gmax, Bmin,
```

### 第4页

```
设置帧率计时器
clock = time.clock()
初始化帧率计时器，用于计算和显示每秒处理的帧数（FPS）。
图像处理与彩色块检测及距离估计
while True:
clock.tick() # 启动帧计时器 / Start FPS timer
img = sensor.snapshot() # 拍摄一帧 / Capture one frame
img_np = img.to_numpy_ref() # 获取图像 NumPy 引用 / Get NumPy reference to
RGB data
# 色块检测：返回多个色块 [x, y, w, h, ...] / Detect color blobs
blobs = cv_lite.rgb888_find_blobs(image_shape, img_np, threshold, min_area,
kernel_size)
```


## 06.CV_lite图像处理专题\29.寻找矩形并测距\29.寻找矩形并测距.pdf

**页数:** 4

### 第1页

```
寻找矩形并测距
寻找矩形并测距
什么是图像轮廓检测与PnP距离估计
设置图像尺寸
初始化摄像头（RGB888 格式）
初始化显示模块
初始化媒体管理器并启动摄像头
设置相机内参和畸变系数
设置帧率计时器
图像处理与轮廓检测及距离估计
参数调整说明
运行本节例程代码 [源码汇总/17.cv_lite/27.rgb888_pnp_distance_from_corners.py]
```

### 第2页

```
轮廓检测：首先通过边缘检测（如Canny）或阈值分割提取图像中的轮廓，然后筛选出规则的
形状（如矩形）。本代码中，轮廓检测可能内嵌在PnP函数中，处理图像以找到关键点（例如
四个角点）。
PnP距离估计：PnP（Perspective-n-Point）算法使用已知的3D点（基于物体实际尺寸）和
对应的2D图像点（检测到的轮廓角点），结合相机内参矩阵和畸变系数，通过最小化重投影
误差计算物体的位姿和距离。公式涉及求解PnP问题，通常使用EPnP或DLT算法。
效果：该操作可以检测图像中的轮廓，并在图像上绘制边界框、角点和距离文本，适用于需要精确
定位的场景。检测结果受图像质量、灯光条件和参数影响，可能出现噪声或误差。
应用场景：轮廓检测和PnP距离估计广泛应用于机器人导航（如避障）、增强现实（AR）、物体跟
踪和工业检测（如测量产品尺寸）。在嵌入式设备上，这种方法结合了高效性和准确性，适合资源
有限的环境。
在实际应用中，相机参数的准确性和物体实际尺寸的测量是关键，以确保距离估算的可靠性。
```

### 第3页

```
初始化媒体管理器并启动摄像头
MediaManager.init()
sensor.run()
初始化媒体资源管理器，并启动摄像头开始捕获图像流。
设置相机内参和畸变系数
此处给的摄像头内参为基于亚博智能K230上的GC2093摄像头标定后得到的数据
camera_matrix = [
1199.1495245491617, 0.0, 670.4213222250077,
0.0, 1200.6879329729338, 475.11122810359876,
0.0, 0.0, 1.0
dist_coeffs = [-0.0331624688297151, 0.04145795463721313, 0.0016964134879770974,
0.0008834973490863845, -0.05414957483933673]
```

### 第4页

```
# 如果距离估计成功
if distance > 0:
img.draw_string_advanced(10, 10, 32, "Dist: %.2fcm" % distance, color=
(0, 255, 0))
img.draw_rectangle(rect[0], rect[1], rect[2], rect[3], color=(255, 0,
0), thickness=2)
img.draw_cross(corners[0][0],corners[0][1],color=
(255,255,255),size=5,thickness=2)
img.draw_cross(corners[1][0],corners[1][1],color=
(255,255,255),size=5,thickness=2)
img.draw_cross(corners[2][0],corners[2][1],color=
(255,255,255),size=5,thickness=2)
```


## 06.CV_lite图像处理专题\3.色块识别-灰度图\3.色块识别-灰度图.pdf

**页数:** 4

### 第1页

```
色块识别-灰度图
色块识别-灰度图
代码片段讲解
设置图像尺寸
初始化摄像头
初始化显示模块
3.5 初始化媒体管理器并启动摄像头
设置连通域检测参数
图像处理与 Blob 检测
参数调整说明
运行本节例程代码 [源码汇总/17.cv_lite/1.grayscale_find_blobs.py]
本节是基于灰度图像的色块识别，K230会检测画面中阈值符合设定的色块，并用矩形框标记出来
```

### 第2页

```
代码片段讲解
import time, os, sys, gc
from machine import Pin
from media.sensor import * # 摄像头模块
from media.display import * # 显示模块
from media.media import * # 媒体管理器
import _thread
import cv_lite # cv_lite 扩展模块
import ulab.numpy as np # 轻量 NumPy
这些模块提供了摄像头控制、图像显示、内存管理和 Blob 检测所需的功能。
设置图像尺寸
image_shape = [480, 640] # 高 x 宽
```

### 第3页

```
threshold：二值化阈值范围，灰度值在 230 到 255 之间的像素被认为是目标区域（适用于检测
min_area：连通域的最小面积，小于此值的区域会被忽略。
kernel_size：图像腐蚀操作的核大小，用于去除噪声。
clock：用于计算帧率。
图像处理与 Blob 检测
while True:
clock.tick()
# 获取一帧图像
img = sensor.snapshot()
img_np = img.to_numpy_ref() # 获取图像数据引用
# 执行灰度图二值连通域检测
blob = cv_lite.grayscale_find_blobs(
```

### 第4页

```
参数调整说明
threshold：根据环境光线调整二值化阈值范围。如果目标区域较暗，可降低范围（如 [100,
200]）；如果目标区域较亮，可提高范围（如 [200, 255]）。
min_area：根据目标大小调整此值，较小的值会检测到更多小区域，较大的值会过滤掉噪声。
kernel_size：用于图像腐蚀，值越大，降噪效果越强，但可能丢失小目标的细节。
```


## 06.CV_lite图像处理专题\30.图像灰度世界白平衡\30.图像灰度世界白平衡.pdf

**页数:** 4

### 第1页

```
图像灰度世界白平衡测试
图像灰度世界白平衡测试
什么是图像灰度世界白平衡
设置图像尺寸
初始化摄像头（RGB888 格式）
初始化显示模块
初始化媒体管理器并启动摄像头
设置帧率计时器
设置白平衡参数
图像处理与白平衡操作
参数调整说明
运行本节例程代码 [源码汇总/17.cv_lite/28.rgb888_white_balance_gray_world_fast_ex.py]
```

### 第2页

```
效果：该操作可以有效修正图像的色温问题，使颜色更自然逼真，同时通过参数调整控制增益和亮
度，避免颜色失真或过度曝光。处理后的图像更适合显示或进一步分析。
应用场景：灰度世界白平衡广泛用于相机图像处理、视频实时校正、手机摄影和机器人视觉等领
域。在嵌入式系统中，它是快速白平衡的首选，因为它不需要复杂的校准硬件，仅依赖算法。
在实际应用中，可调参数如增益限制和亮度增强可以根据环境光线和图像特性进行优化，以平衡颜色准
确性和视觉效果。
import time, os, sys, gc
from machine import Pin
from media.sensor import * # 摄像头接口 / Camera interface
from media.display import * # 显示接口 / Display interface
from media.media import * # 媒体资源管理器 / Media manager
import _thread
```

### 第3页

```
初始化媒体管理器并启动摄像头
MediaManager.init()
sensor.run()
初始化媒体资源管理器，并启动摄像头开始捕获图像流。
设置帧率计时器
clock = time.clock() # 启动帧率计时器 / Start FPS timer
初始化帧率计时器，用于计算和显示每秒处理的帧数（FPS）。
设置白平衡参数
gain_clip = 2.5 # 增益限制系数，防止偏色 / Gain limit to prevent color
blowout
brightness_boost = 1.25 # 亮度增强系数 / Global brightness boost
gain_clip：增益限制系数，用于防止颜色通道过度放大导致的颜色失真。
```

### 第4页

```
白平衡处理：调用 cv_lite.rgb888_white_balance_gray_world_fast_ex() 函数执行灰度世
界白平衡，返回处理后的图像数组。
图像包装和显示：将处理结果包装为 RGB888 图像对象，并显示到屏幕或 IDE 虚拟窗口。
内存管理和帧率输出：调用 gc.collect() 清理内存，并通过 clock.fps() 打印当前帧率。
sensor.stop()
Display.deinit()
os.exitpoint(os.EXITPOINT_ENABLE_SLEEP)
time.sleep_ms(100)
MediaManager.deinit()
参数调整说明
gain_clip：增益限制系数，值越大（如 1.5-3.0）允许更大范围的颜色调整，但可能导致饱和；
值越小（如 1.0）保持原色，建议从 2.0 开始测试，以平衡颜色校正和防止偏色。
```


## 06.CV_lite图像处理专题\4.色块识别-彩色图\3.色块识别-彩色图.pdf

**页数:** 4

### 第1页

```
色块识别-彩色图
色块识别-彩色图
设置图像尺寸
初始化摄像头（RGB888 模式）
初始化显示模块
初始化媒体管理器并启动摄像头
设置彩色块检测参数
图像处理与彩色块检测
参数调整说明
运行本节例程代码 [源码汇总/17.cv_lite/2.rgb888_find_blobs.py]
本节是基于RGB888（即彩色）图像的色块识别，K230会检测画面中阈值符合设定的色块，并用矩形框
观察串行终端输出的帧率信息，在供电稳定的情况下帧率可以稳定在55帧附近
```

### 第2页

```
import time, os, sys, gc
from machine import Pin
from media.sensor import * # 导入摄像头接口 / Camera interface
from media.display import * # 导入显示接口 / Display interface
from media.media import * # 导入媒体资源管理器 / Media manager
import _thread
import cv_lite # cv_lite 扩展模块
import ulab.numpy as np # MicroPython NumPy 类库
这些模块提供了摄像头控制、图像显示、内存管理和彩色块检测所需的功能。
设置图像尺寸
image_shape = [480, 640] # 高 x 宽 / Height x Width
定义图像的分辨率为 480x640（高度 x 宽度），后续会根据此尺寸初始化摄像头和显示模块。
```

### 第3页

```
threshold：颜色检测阈值范围，格式为 [Rmin, Rmax, Gmin, Gmax, Bmin, Bmax]，表示
RGB 三个通道的取值范围。此处设置为检测红色区域（R 通道范围为 120-255，G 和 B 通道范围为
0-50）。
min_area：连通域的最小面积，小于此值的区域会被忽略。
kernel_size：图像腐蚀和膨胀操作的核大小，用于预处理图像以去除噪声。
clock：用于计算帧率。
图像处理与彩色块检测
while True:
clock.tick()
# 拍摄一帧图像 / Capture a frame
img = sensor.snapshot()
img_np = img.to_numpy_ref() # 获取 RGB888 ndarray 引用
```

### 第4页

```
程序退出时，停止摄像头、释放显示模块资源，并清理媒体管理器。
参数调整说明
threshold：根据目标颜色调整 RGB 通道的阈值范围。例如：
检测红色：[120, 255, 0, 50, 0, 50]（R 高，G 和 B 低）。
检测绿色：[0, 50, 120, 255, 0, 50]（G 高，R 和 B 低）。
检测蓝色：[0, 50, 0, 50, 120, 255]（B 高，R 和 G 低）。
min_area：根据目标大小调整此值，较小的值会检测到更多小区域，较大的值会过滤掉噪声。
kernel_size：用于图像腐蚀和膨胀，值越大，降噪效果越强，但可能丢失小目标的细节。
```


## 06.CV_lite图像处理专题\5.圆形识别-灰度图\5.圆形识别-灰度图.pdf

**页数:** 4

### 第1页

```
圆形识别-灰度图
圆形识别-灰度图
代码片段讲解
设置图像尺寸
初始化摄像头
初始化显示模块
初始化媒体管理器并启动摄像头
设置霍夫圆检测参数
图像处理与霍夫圆检测
参数调整说明
运行本节例程代码 [源码汇总/17.cv_lite/3.grayscale_find_circles.py]
本节使用 cv_lite 扩展模块来实现圆检测，并通过摄像头实时捕获图像，在检测到圆形目标后绘制圆
```

### 第2页

```
代码片段讲解
import time, os, sys, gc
from machine import Pin
from media.sensor import * # 摄像头接口 / Camera interface
from media.display import * # 显示接口 / Display interface
from media.media import * # 媒体资源管理器 / Media manager
import _thread
import cv_lite # cv_lite 扩展模块（包含圆检测函数）
import ulab.numpy as np # NumPy-like ndarray for MicroPython
这些模块提供了摄像头控制、图像显示、内存管理和霍夫圆检测所需的功能。
设置图像尺寸
image_shape = [480, 640] # 高 x 宽 / Height x Width
```

### 第3页

```
dp = 1 # 累加器分辨率比 / Inverse ratio of resolution
minDist = 20 # 圆心最小距离 / Minimum distance between centers
param1 = 80 # Canny 高阈值 / Upper threshold for Canny edge detector
param2 = 20 # 累加器阈值 / Accumulator threshold for center detection
minRadius = 10 # 最小圆半径 / Minimum radius to detect
maxRadius = 50 # 最大圆半径 / Maximum radius to detect
clock = time.clock() # 启动帧率计时器 / Start FPS timer
dp：累加器分辨率比，值为 1 表示累加器分辨率与输入图像相同，值越大检测速度越快但精度越
minDist：检测到的圆心之间的最小距离，用于避免重复检测同一圆。
param1：Canny 边缘检测的高阈值，用于边缘提取，值越大检测到的边缘越少。
param2：累加器阈值，用于圆心检测，值越小检测到的圆越多（但可能包含噪声）。
minRadius 和 maxRadius：限制检测圆的半径范围，仅检测符合此范围的圆。
```

### 第4页

```
绘制圆形：遍历检测到的每个圆，在图像上绘制一个黄色圆形轮廓（color=(255, 255, 0)）标
注目标区域。
显示图像：将处理后的图像显示到屏幕或 IDE 虚拟窗口。
内存管理和帧率输出：调用 gc.collect() 清理内存，并通过 clock.fps() 打印当前帧率。
sensor.stop()
Display.deinit()
os.exitpoint(os.EXITPOINT_ENABLE_SLEEP)
time.sleep_ms(100)
MediaManager.deinit()
程序退出时，停止摄像头、释放显示模块资源，并清理媒体管理器。
参数调整说明
dp：调整累加器分辨率比，值越大检测速度越快，但可能错过一些圆，建议从 1 开始测试。
```


## 06.CV_lite图像处理专题\6.圆形识别-彩色图\6.圆形识别-彩色图.pdf

**页数:** 4

### 第1页

```
圆形识别-彩色图
圆形识别-彩色图
设置图像尺寸
初始化摄像头（RGB888 格式）
初始化显示模块
初始化媒体管理器并启动摄像头
设置霍夫圆检测参数
图像处理与霍夫圆检测
参数调整说明
运行本节例程代码 [源码汇总/17.cv_lite/4.rgb888_find_circles.py]
本节我们将结合 cv_lite 扩展模块在嵌入式设备上实现 RGB888 格式的霍夫圆检测
```

### 第2页

```
import time, os, sys, gc
from machine import Pin
from media.sensor import * # 导入摄像头接口 / Camera interface
from media.display import * # 导入显示接口 / Display interface
from media.media import * # 导入媒体资源管理器 / Media manager
import _thread
import cv_lite # 导入 cv_lite 扩展模块 / cv_lite extension
import ulab.numpy as np # MicroPython 类 NumPy 库
设置图像尺寸
image_shape = [480, 640] # 高 x 宽 / Height x Width
定义图像的分辨率为 480x640（高度 x 宽度），后续会根据此尺寸初始化摄像头和显示模块。
初始化摄像头（RGB888 格式）
```

### 第3页

```
设置霍夫圆检测参数
dp = 1 # 累加器分辨率与图像分辨率的反比 / Inverse ratio of accumulator
resolution
minDist = 30 # 检测到的圆心最小距离 / Minimum distance between detected centers
param1 = 80 # Canny边缘检测高阈值 / Higher threshold for Canny edge detection
param2 = 20 # 霍夫变换圆心检测阈值 / Threshold for center detection in
accumulator
minRadius = 10 # 检测圆最小半径 / Minimum circle radius
maxRadius = 50 # 检测圆最大半径 / Maximum circle radius
clock = time.clock() # 启动帧率计时器 / Start FPS timer
dp：累加器分辨率比，值为 1 表示与图像分辨率相同，值越大检测速度越快但精度可能降低。
minDist：检测到的圆心之间的最小距离，用于避免重复检测同一圆。
```

### 第4页

```
绘制圆形：遍历检测到的每个圆，在图像上绘制一个红色圆形轮廓（color=(255, 0, 0)）标注
显示图像：将处理后的图像显示到屏幕或 IDE 虚拟窗口。
内存管理和帧率输出：调用 gc.collect() 清理内存，并通过 clock.fps() 打印当前帧率。
sensor.stop()
Display.deinit()
os.exitpoint(os.EXITPOINT_ENABLE_SLEEP)
time.sleep_ms(100)
MediaManager.deinit()
参数调整说明
dp：调整累加器分辨率比，值越大检测速度越快，但可能错过一些圆，建议从 1 开始测试。
minDist：根据圆的大小和分布调整，若圆之间距离较近，可减小此值；若检测到重复圆，可增
param1：Canny 边缘检测高阈值，值越大检测到的边缘越少，若环境噪声多可适当增加此值。
```


## 06.CV_lite图像处理专题\7.角点识别-灰度图\7.角点识别-灰度图.pdf

**页数:** 4

### 第1页

```
灰度图角点检测
灰度图角点检测
什么是图像灰度图角点检测
设置图像尺寸
初始化摄像头（GRAYSCALE 格式）
初始化显示模块
初始化媒体管理器并启动摄像头
设置帧率计时器
设置角点检测参数
图像处理与角点检测
参数调整说明
运行本节例程代码 [源码汇总/17.cv_lite/29.grayscale_find_corners]
```

### 第2页

```
什么是图像灰度图角点检测
图像灰度图角点检测是一种计算机视觉技术，用于识别图像中亮度变化剧烈的点（即角点），这些点通
常是物体的边缘或角落，具有较高的特征性。角点检测基于灰度图像，常用算法如 Shi-Tomasi 角点检
测器，能高效提取稳定的关键点。
操作原理：角点检测算法（如 Shi-Tomasi）首先计算图像的梯度矩阵（Hessian 矩阵），然后评估
每个像素的角点响应值（基于局部窗口的特征值）。通过设置质量阈值和最小距离，筛选出高质量
的角点。公式涉及计算像素的特征值 λ1 和 λ2，如果 min(λ1, λ2) > 阈值，则认为是角点。该过程
在灰度图像上进行，以减少计算量。
效果：检测结果突出图像中的关键点，并可用于后续处理如物体跟踪或匹配。处理后，图像上会标
记角点，提高视觉分析的准确性，但检测精度受图像噪声和参数影响。
应用场景：灰度图角点检测广泛用于实时物体跟踪（如 SLAM）、运动检测、图像配准和机器人视
觉等领域。在嵌入式设备上，由于其计算效率高，它适合资源受限的环境，如摄像头实时处理。
```

### 第3页

```
初始化显示模块，使用 ST7701 驱动芯片，分辨率与图像尺寸一致。to_ide=True 表示图像会同时传输
到 IDE 进行虚拟显示，quality=50 设置图像传输质量。
初始化媒体管理器并启动摄像头
MediaManager.init()
sensor.run()
初始化媒体资源管理器，并启动摄像头开始捕获图像流。
设置帧率计时器
clock = time.clock() # 启动帧率计时器 / Start FPS timer
初始化帧率计时器，用于计算和显示每秒处理的帧数（FPS）。
设置角点检测参数
max_corners = 20 # 最大角点数 / Maximum number of corners
quality_level = 0.01 # Shi-Tomasi质量因子 / Corner quality factor (0.01 ~
```

### 第4页

```
gc.collect()
# 打印当前帧率和角点数量 / Print current FPS and number of corners
print("fps:", clock.fps(), "| corners:", len(corners) // 2)
图像捕获：通过 sensor.snapshot() 获取一帧图像，并通过 to_numpy_ref() 将其转换为
NumPy 数组引用。
角点检测处理：调用 cv_lite.grayscale_find_corners() 函数执行角点检测，返回角点坐标
绘制和显示：遍历检测到的角点，在图像上绘制圆圈标记，并显示到屏幕或 IDE 虚拟窗口。
内存管理和帧率输出：调用 gc.collect() 清理内存，并通过 clock.fps() 打印当前帧率和角
sensor.stop()
Display.deinit()
os.exitpoint(os.EXITPOINT_ENABLE_SLEEP)
time.sleep_ms(100)
```


## 06.CV_lite图像处理专题\8.角点识别-彩色图\角点识别-彩色图.pdf

**页数:** 4

### 第1页

```
彩色图角点检测
彩色图角点检测
什么是图像RGB888角点检测
设置图像尺寸
初始化摄像头（RGB888 格式）
初始化显示模块
初始化媒体管理器并启动摄像头
设置帧率计时器
设置角点检测参数
图像处理与角点检测
参数调整说明
运行本节例程代码 [源码汇总/17.cv_lite/30.rgb888_find_corners.py]
```

### 第2页

```
什么是图像RGB888角点检测
图像RGB888角点检测是一种计算机视觉技术，用于识别彩色图像（RGB888格式）中亮度或颜色变化剧
烈的点（即角点），这些点通常位于物体的边缘或角落，具有较高的特征性。角点检测基于彩色图像的
灰度转换或直接处理，常用算法如 Shi-Tomasi 角点检测器，能高效提取稳定的关键点。
操作原理：角点检测算法首先将 RGB888 图像转换为灰度图像或直接在彩色空间计算梯度矩阵
（Hessian 矩阵），然后评估每个像素的角点响应值（基于局部窗口的特征值）。通过设置质量阈
值和最小距离，筛选出高质量的角点。公式涉及计算像素的特征值 λ1 和 λ2，如果 min(λ1, λ2) >
阈值，则认为是角点。该过程在 RGB888 图像上进行，以利用彩色信息增强检测精度。
效果：检测结果突出图像中的关键点，并在图像上标记它们，提高视觉分析的准确性。处理后，角
点可用于后续任务如物体跟踪或匹配，但检测精度受图像噪声、颜色失真和参数影响。
应用场景：RGB888角点检测广泛用于实时物体跟踪（如视觉SLAM）、运动检测、图像配准和机
器人视觉等领域。在嵌入式设备上，由于其计算效率高，它适合资源受限的环境，如摄像头实时处
```

### 第3页

```
初始化显示模块，使用虚拟显示驱动（Display.VIRT），分辨率与图像尺寸一致。to_ide=True 表示图
像会同时传输到 IDE 进行虚拟显示，quality=50 设置图像传输质量。
初始化媒体管理器并启动摄像头
MediaManager.init()
sensor.run()
初始化媒体资源管理器，并启动摄像头开始捕获图像流。
设置帧率计时器
clock = time.clock() # 启动帧率计时器 / Start FPS timer
初始化帧率计时器，用于计算和显示每秒处理的帧数（FPS）。
设置角点检测参数
max_corners = 20 # 最大角点数 / Maximum number of corners
quality_level = 0.01 # Shi-Tomasi质量因子 / Corner quality factor (0.01 ~
```

### 第4页

```
gc.collect()
# 打印当前帧率和角点数量 / Print current FPS and number of corners
print("fps:", clock.fps(), "| corners:", len(corners) // 2)
图像捕获：通过 sensor.snapshot() 获取一帧图像，并通过 to_numpy_ref() 将其转换为
NumPy 数组引用。
角点检测处理：调用 cv_lite.rgb888_find_corners() 函数执行角点检测，返回角点坐标数
绘制和显示：遍历检测到的角点，在图像上绘制绿色圆圈标记，并显示到屏幕或 IDE 虚拟窗口。
内存管理和帧率输出：调用 gc.collect() 清理内存，并通过 clock.fps() 打印当前帧率和角
sensor.stop()
Display.deinit()
os.exitpoint(os.EXITPOINT_ENABLE_SLEEP)
time.sleep_ms(100)
```


## 06.CV_lite图像处理专题\9.边缘识别-灰度图\9.边缘识别-灰度图.pdf

**页数:** 3

### 第1页

```
边缘检测-灰度图
边缘检测-灰度图
设置图像尺寸
初始化摄像头
初始化显示模块
初始化媒体管理器并启动摄像头
设置边缘检测参数
图像处理与边缘检测
参数调整说明
运行本节例程代码 [源码汇总/17.cv_lite/7.grayscale_find_edges.py]
本节我们将结合 cv_lite 扩展模块在嵌入式设备上实现灰度图边缘检测（Canny 算法）。
```

### 第2页

```
import time, os, sys, gc
from machine import Pin
from media.sensor import * # 摄像头接口 / Camera interface
from media.display import * # 显示接口 / Display interface
from media.media import * # 媒体资源管理器 / Media manager
import _thread
import cv_lite # cv_lite 扩展模块（包含边缘检测）
import ulab.numpy as np # NumPy-like ndarray for MicroPython
设置图像尺寸
image_shape = [480, 640] # 高 x 宽 / Height x Width
定义图像的分辨率为 480x640（高度 x 宽度），后续会根据此尺寸初始化摄像头和显示模块。
初始化摄像头
```

### 第3页

```
图像处理与边缘检测
while True:
clock.tick()
# 拍摄一帧图像 / Capture a frame
img = sensor.snapshot()
img_np = img.to_numpy_ref() # 获取 ndarray 引用 / Get ndarray reference
# 调用 cv_lite 扩展执行边缘检测 / Perform edge detection
# 返回灰度边缘图像 ndarray / Returns edge image ndarray
edge_np = cv_lite.grayscale_find_edges(
image_shape, img_np, threshold1, threshold2)
# 包装边缘图像用于显示 / Wrap ndarray as image for display
img_out = image.Image(image_shape[1], image_shape[0], image.GRAYSCALE,
```


## 07.码类识别\1. 条形码识别\条形码识别.pdf

**页数:** 8

### 第1页

```
例程实验效果简介
find_barcodes([roi])
BarCode类
corners
payload
rotation
quality
例程实验效果简介
这一节我们来用K230识别一下条形码，首先我们用条形码生成器来生成一个条形码图片
（可以使用我们附件里提供的条形码生成工具，也可以在网上搜素在线生成条形码）
在输入框里输入英文或数字内容，点击生成条形码按钮即可生成
我们把生成的条形码放大
```

### 第2页

```
本节K230部分的例程代码位于：【源码汇总 / 06.Codes / 01.find_barcodes.py】
我们用CanMV IDE打开例程代码，将K230用USB连接到电脑上
点击CanMV IDE左下角的运行按钮运行例程
用摄像头对准刚刚生成的二维码，可以看到成功识别到了条形码的内容
同时CanMV IDE的左下角也会输出我们的识别结果
本节我们要用的的外设主要是摄像头模块
条形码的检测和识别 由 K230中的 find_barcodes() 方法实现，该方法属于image模块
```

### 第3页

```
# 导入必要的模块 Import required modules
import time
import gc
from media.sensor import Sensor
from media.display import Display
from media.media import MediaManager
import image
# 定义条形码类型映射字典 Define barcode type mapping dictionary
BARCODE_TYPES = {
image.EAN2: "EAN2",
image.EAN5: "EAN5",
image.EAN8: "EAN8",
```

### 第4页

```
# 初始化media资源管理器 Initialize media resource manager
MediaManager.init()
# 启动sensor Start the sensor
sensor.run()
# 创建时钟对象用于FPS计算 Create clock object for FPS calculation
clock = time.clock()
while True:
clock.tick()
# 捕获图像 Capture image
img = sensor.snapshot()
# 查找图像中所有条形码 Find all barcodes in the image
codes = img.find_barcodes()
```


## 07.码类识别\2. 二维码识别\二维码识别.pdf

**页数:** 8

### 第1页

```
例程实验效果简介
find_qrcodes()
类 QRCode
corners
payload
version
ecc_level
data_type
is_numeric
is_alphanumeric
is_binary
is_kanji
```

### 第2页

```
二维码的纠错等级分为L、M、Q、H四个级别，纠错能力分别为7%、15%、25%和30%。当二维
码部分损坏或被遮挡时，更高的纠错等级可以确保二维码仍能被正确识别和解码。但需注意，较高
的纠错等级会增加二维码的密度和复杂度，使图案更密集。在实际应用中，通常根据使用环境选择
合适的纠错级别
我们把生成的二维码放大
我们用CanMV IDE打开例程代码，将K230用USB连接到电脑上
点击CanMV IDE左下角的运行按钮运行例程
用摄像头对准刚刚生成的二维码，可以看到成功识别到了条形码的内容
```

### 第3页

```
我们在生成二维码的时候选择了高纠错级别（30%）, 所以我们给二维码上面覆盖一些干扰，试一下能不
可以看到高纠错级别（30%）的二维码是有比较不错的抗干扰能力的
本节例程源码位于 【源码汇总 / 06.Codes / 02.find_qrcodes.py】
本节我们要用的的外设主要是摄像头模块
二维码的检测和识别 由 K230中的 find_qrcodes() 方法实现，该方法属于image模块
```

### 第4页

```
import time
import math
import os
import gc
from media.sensor import Sensor
from media.display import Display
from media.media import MediaManager
def init_camera():
Initialize camera sensor with specified settings
初始化摄像头传感器及其参数设置
sensor = Sensor()
sensor.reset() # Reset sensor to default settings | 重置传感器到默认设置
```


## 07.码类识别\3. AprilTag标签识别\AprilTag标签识别.pdf

**页数:** 11

### 第1页

```
AprilTag
AprilTag标签识别
例程实验效果简介
find_apriltags()
类 AprilTag
corners
family
rotation
decision_margin
hamming
goodness
x_translation
```

### 第2页

```
6. 易于制作：用户可以方便地打印出AprilTag，制作标签用于实验或应用。
由于这些优点，AprilTag被广泛应用于机器人、无人机、AR/VR等多个领域，成为视觉定位和物体
识别的热门选择。
我们已经生成了tag36h11家族的587个标签，放在【K230 教程\0.开发板资料\AprilTags】目录下，可以
直接用来作识别。大家也可以使用CanMV IDE上自带的AprilTag生成器自行生成其它家族的AprilTag标
运行例程代码，将摄像头对准待识别的AprilTag码，可以看到AprilTag码被红框和绿色的十字箭头标示
在CanMV IDE的串行终端输出处，可以看到输出了如下信息：
```

### 第3页

```
Tag Family TAG36H11, Tag ID 0, rotation 2.835588 (degrees)
其中rotation代表着旋转偏移
本节我们要用的的外设主要是摄像头模块
AprilTag的检测和识别 由 K230中的 find_apriltags() 方法实现，该方法属于image模块
```

### 第4页

```
# Import required modules
# 导入所需模块
import time, math, os, gc
from media.sensor import *
from media.display import *
from media.media import *
from libs.YbProtocol import YbProtocol
from ybUtils.YbUart import YbUart
# uart = None
uart = YbUart(baudrate=115200)
pto = YbProtocol()
# AprilTag code supports processing up to 6 tag families simultaneously
```


## 07.码类识别\4. DM码识别\DM码识别.pdf

**页数:** 7

### 第1页

```
例程效果简介
什么是DM码
DM码和 QRCode（二维码）的区别
例程效果简介
什么是DM码
DM码（Data Matrix码）是一种二维条码，有以下特点：
1. 形状为正方形或长方形，由黑白点阵组成
2. 支持较小尺寸，适合小面积标识
3. 抗损坏能力强，即使破损30%仍可读取
4. 编码密度高，可存储更多数据
DM码和 QRCode（二维码）的区别
1. 外观识别：
```

### 第2页

```
连接IDE后点击左下角运行按钮，用K230对准我们刚刚生成的DM码，可以看到屏幕上识别出了DM码的
右边中括号里的[1.00]指的是DM码旋转偏移的角度
```

### 第3页

```
需要注意的是，DM的识别成功率比QRCode二维码低，如果一直无法识别，可以尝试旋转DM码
本节完整例程代码文件位于 [ 源码汇总 / 06.Codes / 04.find_datamatrices]
# 使用默认配置构造 Sensor 对象
# Create a Sensor object with default configuration
sensor = Sensor()
# 重置 sensor
# Reset the sensor
sensor.reset()
# 设置输出大小和格式
# Set the output size and pixel format
sensor.set_framesize(width=DETECT_WIDTH, height=DETECT_HEIGHT)
sensor.set_pixformat(Sensor.RGB565)
```

### 第4页

```
# 启动 sensor
# Start the sensor
sensor.run()
fps = time.clock()
while True:
fps.tick()
# 检查是否应该退出
# Check if we should exit
if os.exitpoint():
img = sensor.snapshot()
# 遍历图像中的 Data Matrix 条形码
# Iterate through the Data Matrix codes found in the image
```


## 04.图形检测\4.物体边缘检测\物体边缘检测.pdf

**页数:** 3

### 第1页

```
物体边缘检测
物体边缘检测
例程实验效果简介
边缘检测函数
find_edge()
例程实验效果简介
【边缘检测】 是图像处理和计算机视觉中的基本问题，【边缘检测】的目的是标识数字图像中亮
度变化明显的点。图像属性中的显著变化通常反映了属性的重要事件和变化。
本节例程代码位于：【源码汇总 / 04.Detecting / 04.edges.py】
我们用CanMV IDE打开例程代码，将K230用USB连接到电脑上
点击CanMV IDE左下角的运行按钮，
将K230的摄像头对准周围的物体
```

### 第2页

```
# 初始化设备 / Initialize devices
sensor = init_sensor()
init_display()
MediaManager.init()
sensor.run()
# 初始化时钟 / Initialize clock
clock = time.clock()
# 计算显示偏移量以居中显示 / Calculate display offsets for center alignment
x_offset = round((DISPLAY_WIDTH - FRAME_WIDTH) / 2)
y_offset = round((DISPLAY_HEIGHT - FRAME_HEIGHT) / 2)
while True:
clock.tick() # 更新时钟 / Update clock
```

### 第3页

```
包含了完整的异常处理机制
程序结束时会进行资源清理（停止传感器、清理显示、垃圾回收）
边缘检测函数
find_edge()
image.find_edges(edge_type[, threshold])
该函数将图像转换为黑白图像，仅保留边缘为白色像素。
edge_type 可选值包括：
image.EDGE_SIMPLE - 简单的阈值高通滤波算法
image.EDGE_CANNY - Canny 边缘检测算法
threshold 是包含低阈值和高阈值的二元元组。您可以通过调整该值来控制边缘质量，默认设置
为 (100, 200)。
注意： 此方法仅支持灰度图像。
```


## 04.图形检测\5.巡线基础：快速线性回归\巡线基础：快速线性回归.pdf

**页数:** 3

### 第1页

```
巡线基础：快速线性回归
巡线基础：快速线性回归
例程实验效果简介
关键部分代码
快速线性回归算法
get_regression()
例程实验效果简介
【快速线性回归】 是智能小车巡线常用的策略之一。
本节例程代码位于：【源码汇总 / 04.Detecting / 05.linear_regression_fast.py】
我们用CanMV IDE打开例程代码，将K230用USB连接到电脑上
点击CanMV IDE左下角的运行按钮，
将K230的摄像头对准【白底黑线】的跑道
```

### 第2页

```
关键部分代码
# 初始化设备 / Initialize devices
sensor = init_sensor()
init_display()
sensor.run()
clock = time.clock()
# 计算显示偏移量以居中显示 / Calculate display offsets for center alignment
x_offset = round((DISPLAY_WIDTH - SENSOR_WIDTH) / 2)
y_offset = round((DISPLAY_HEIGHT - SENSOR_HEIGHT) / 2)
while True:
clock.tick()
# 捕获图像 / Capture image
```

### 第3页

```
get_regression()
image.get_regression(thresholds[, invert=False[, roi[, x_stride=2[, y_stride=1[,
area_threshold=10[, pixels_threshold=10[, robust=False]]]]]]])
对图像所有阈值像素进行线性回归计算。这一计算通过最小二乘法进行，通常速度较快，但不能处理任
何异常值。 若 robust 为True，则将使用泰尔指数。泰尔指数计算图像中所有阈值像素间的所有斜率的
中值。 若在阈值转换后设定太多像素，即使在80x60的图像上，这一N^2操作也可能将您的FPS降到5以
下。 但是，只要阈值转换后的进行设置的像素数量较少，即使在超过30%的阈值像素为异常值的情况
下，线性回归也依然有效。
这一方法返回的是一个 image.line 对象。
thresholds 必须是元组列表。 [(lo, hi), (lo, hi), …, (lo, hi)] 定义你想追踪的颜色范围。 对于灰度图像，每
个元组需要包含两个值 - 最小灰度值和最大灰度值。 仅考虑落在这些阈值之间的像素区域。 对于
RGB565图像，每个元组需要有六个值(l_lo，l_hi，a_lo，a_hi，b_lo，b_hi) - 分别是LAB L，A和B通道
```


## 05.颜色识别\2.物体计数\物体计数.pdf

**页数:** 7

### 第1页

```
例程实验效果简介
为什么我的识别效果不好？
例程实验效果简介
基于上一节我们学习过的颜色识别，这一节我们来尝试统计颜色相近的物体个数
这里我们使用配套资料中的【金币生成】工具来生成随机数量的金币图片
生成一张如下图所示的图片：
```

### 第2页

```
然后我们运行这一节的例程代码，用摄像头对准这张图片，可以看到屏幕左上角识别出来了图片中有多
我们可以多生成几张图片测试一下，可以看到识别的速度还是很快的，准确率也比较高
本节例程代码文件位于【/ 源码汇总 / 05.Color / 02.item_count.py】
import time
import os
import sys
from media.sensor import Sensor
from media.display import Display
from media.media import MediaManager
# 常量定义 / Constants definition
SCREEN_WIDTH = 640
SCREEN_HEIGHT = 480
```

### 第3页

```
sensor = Sensor()
sensor.reset()
sensor.set_framesize(width=SCREEN_WIDTH, height=SCREEN_HEIGHT)
sensor.set_pixformat(Sensor.RGB565)
return sensor
def init_display():
初始化显示设备
Initialize display device
# 初始化3.5寸MIPI屏幕和IDE显示
# Initialize 3.5-inch MIPI screen and IDE display
Display.init(Display.ST7701,width=SCREEN_WIDTH,height=SCREEN_HEIGHT,to_ide=True
MediaManager.init()
```

### 第4页

```
# 初始化设备 / Initialize devices
sensor = init_camera()
init_display()
sensor.run()
# 创建时钟对象用于FPS计算 / Create clock object for FPS calculation
clock = time.clock()
while True:
clock.tick()
# 捕获图像 / Capture image
img = sensor.snapshot()
# 处理图像 / Process image
blobs = process_frame(img, TRACK_THRESHOLD[0])
```


## 05.颜色识别\4.K230 颜色巡线\4.K230 颜色巡线.pdf

**页数:** 5

### 第1页

```
4.K230 颜色巡线
4.K230 颜色巡线
1. 环境准备
2. 代码结构概述
3. 代码讲解
3.1 导入库
3.2 定义参数
3.3 初始化函数
3.4 PID计算
3.5 处理图像
3.6 主循环
3.7 流程图
```

### 第2页

```
这里导入了必要的库，包括时间模块、媒体传感器、显示和串口通信库。YbUart用于与电机控制器进
行串口通信。
3.2 定义参数
DISPLAY_WIDTH = 640 # LCD显示宽度
DISPLAY_HEIGHT = 480 # LCD显示高度
THRESHOLDS = [
((21, 33, -15, 9, -9, 6)), # 黑线
((40, 86, -44, -20, -24, 25)), # 绿
KP = 1
KI = 0.1
KD = 0.2
BASE_SPEED = 300
```

### 第3页

```
integral = 100
elif integral < -100:
integral = -100
output = KP * error + KI * integral + KD * derivative
left_speed = BASE_SPEED - output
right_speed = BASE_SPEED + output
prev_error = error
return int(left_speed), int(right_speed)
此函数用于计算PID控制输出：
计算当前误差、积分和微分。
限制积分的最大值以防止积分饱和。
计算左右电机的速度。
```

### 第4页

```
threshold = THRESHOLDS[color_index]
detect_color = get_closest_rgb(threshold)
while True:
clock.tick()
img = sensor.snapshot()
blobs = img.find_blobs([threshold], roi=(0, DISPLAY_HEIGHT//2,
DISPLAY_WIDTH, DISPLAY_HEIGHT//2))
if blobs:
process_blobs(img, blobs, detect_color)
uart.send("$0,0#")
fps = clock.fps()
draw_fps(img, fps)
```





## 绘制圆形

**页数:** 3

### 第1页

```
API 文档
draw_circle
例程运行效果
本节我们介绍绘制线条的draw_circle()方法
API 文档
draw_circle
image.draw_circle(x, y, radius[, color[, thickness=1[, fill=False]]])
在图像上绘制一个圆形。参数可以分别传入 x, y, radius，也可以作为元组 (x, y, radius) 一起
color: 表示颜色的 RGB888 元组，适用于灰度或 RGB565 图像，默认为白色。对于灰度图像，还
可以传递像素值（范围 0-255）；对于 RGB565 图像，可以传递字节翻转的 RGB565 值。
thickness: 控制圆形边框的像素宽度，默认为 1。
fill: 设置为 True 时，将填充圆形内部，默认为 False。
该方法返回图像对象，允许通过链式调用其他方法。
# Import required modules
# 导入所需的模块
import time, os, urandom, sys, math
# Import display and media related modules
# 导入显示和媒体相关模块
from media.display import *
from media.media import *
```

### 第2页

```
# Create main background image with white color
# 创建白色背景的主图像
img = image.Image(DISPLAY_WIDTH, DISPLAY_HEIGHT, image.ARGB8888)
img.clear()
img.draw_rectangle(0, 0, DISPLAY_WIDTH, DISPLAY_HEIGHT,color=
(255,255,255),fill=True)
# Initialize display with ST7701 driver
# 使用ST7701驱动初始化显示器
Display.init(Display.ST7701, width = DISPLAY_WIDTH, height = DISPLAY_HEIGHT,
to_ide = True)
# Initialize media manager
# 初始化媒体管理器
MediaManager.init()
img.draw_circle(320, 240, 150, color=(50, 50, 50), thickness=8) # 外圈
img.draw_circle(320, 240, 130, color=(80, 80, 80), thickness=5) # 内圈
# 中心轮毂
img.draw_circle(320, 240, 40, color=(100, 100, 100), fill=True) # 填充
img.draw_circle(320, 240, 40, color=(50, 50, 50), thickness=3) # 轮毂边
img.draw_circle(320, 240, 15, color=(30, 30, 30), fill=True) # 轮毂中
for i in range(8):
```

### 第3页

```
# Cleanup and deinitialize display
# 清理并反初始化显示器
Display.deinit()
os.exitpoint(os.EXITPOINT_ENABLE_SLEEP)
time.sleep_ms(100)
# Release media resources
# 释放媒体资源
MediaManager.deinit()
if __name__ == "__main__":
# Enable exit points and run display test
# 启用退出点并运行显示测试
os.exitpoint(os.EXITPOINT_ENABLE)
display_test()
例程运行效果
可以看到，我们在屏幕的中心用圆形绘制了一个类似于“机械轴承”或者“车轮”的图形
```


## 绘制矩形

**页数:** 3

### 第1页

```
API 文档
draw_rectangle
例程运行效果
本节我们介绍绘制线条的draw_rectangle()方法
API 文档
draw_rectangle
image.draw_rectangle(x, y, w, h[, color[, thickness=1[, fill=False]]])
在图像上绘制一个矩形。可以分别传入参数 x, y, w, h，也可以作为元组 (x, y, w, h) 一起传
color: 表示颜色的 RGB888 元组，适用于灰度或 RGB565 图像，默认为白色。对于灰度图像，还
可以传递像素值（范围 0-255）；对于 RGB565 图像，可以传递字节翻转的 RGB565 值。
thickness: 控制矩形边框的像素宽度，默认为 1。
fill: 设置为 True 时，将填充矩形内部，默认为 False。
该方法返回图像对象，允许通过链式调用其他方法。
不支持压缩图像和 Bayer 格式图像。
# Import required modules
# 导入所需的模块
import time, os, urandom, sys, math
# Import display and media related modules
# 导入显示和媒体相关模块
from media.display import *
```

### 第2页

```
# Create main background image with white color
# 创建白色背景的主图像
img = image.Image(DISPLAY_WIDTH, DISPLAY_HEIGHT, image.ARGB8888)
img.clear()
img.draw_rectangle(0, 0, DISPLAY_WIDTH, DISPLAY_HEIGHT,color=
(255,255,255),fill=True)
# Initialize display with ST7701 driver
# 使用ST7701驱动初始化显示器
Display.init(Display.ST7701, width = DISPLAY_WIDTH, height = DISPLAY_HEIGHT,
to_ide = True)
# Initialize media manager
# 初始化媒体管理器
MediaManager.init()
# 主要的装饰性矩形图案 - 居中调整
# 使用不同深浅的天蓝色营造层次感
# 深色天蓝色 - 中央水平线
img.draw_rectangle(120, 160, 400, 160, color=(0, 191, 255), thickness=2)
# 左侧装饰性小矩形
img.draw_rectangle(120, 160, 50, 50, color=(135, 206, 235), fill=True)
# 浅天蓝色
```

### 第3页

```
except BaseException as e:
print(f"Exception {e}")
# Cleanup and deinitialize display
# 清理并反初始化显示器
Display.deinit()
os.exitpoint(os.EXITPOINT_ENABLE_SLEEP)
time.sleep_ms(100)
# Release media resources
# 释放媒体资源
MediaManager.deinit()
if __name__ == "__main__":
# Enable exit points and run display test
# 启用退出点并运行显示测试
os.exitpoint(os.EXITPOINT_ENABLE)
display_test()
例程运行效果
```


## 绘制椭圆

**页数:** 3

### 第1页

```
例程运行效果
本节我们介绍绘制椭圆的draw_ellipse()方法
draw_ellipse函数可实现在图像上绘制一个椭圆。
image.draw_ellipse(cx, cy, rx, ry, color, thickness=1)
cx, cy：椭圆中心的坐标。
rx, ry：椭圆的半径（x轴和y轴方向）。
color：椭圆的颜色。
thickness：椭圆边框的厚度（默认为1）。
详情请参考OpenMV的官方文档
# Import required modules
# 导入所需的模块
import time, os, urandom, sys, math
# Import display and media related modules
# 导入显示和媒体相关模块
from media.display import *
from media.media import *
from random import randint
# Define display resolution constants
# 定义显示分辨率常量
DISPLAY_WIDTH = 640
```

### 第2页

```
img.clear()
img.draw_rectangle(0, 0, DISPLAY_WIDTH, DISPLAY_HEIGHT,color=
(255,255,255),fill=True)
# Initialize display with ST7701 driver
# 使用ST7701驱动初始化显示器
Display.init(Display.ST7701, width = DISPLAY_WIDTH, height = DISPLAY_HEIGHT,
to_ide = True)
# Initialize media manager
# 初始化媒体管理器
MediaManager.init()
for i in range(10):
x = randint(0, 2 * img.width()) - img.width() // 2
y = randint(0, 2 * img.height()) - img.height() // 2
rx = randint(0, max(img.height(), img.width()) // 2)
ry = randint(0, max(img.height(), img.width()) // 2)
rot = randint(0, 360)
r = randint(0, 127) + 128
g = randint(0, 127) + 128
b = randint(0, 127) + 128
# 如果第一个参数是缩放器，则此方法需要传递x，y，半径x 和 半径y。
```


## 绘制箭头

**页数:** 3

### 第1页

```
API 文档
例程运行效果
本节我们介绍绘制线条的draw_arrow()方法
API 文档
image.draw_arrow(x0, y0, x1, y1[, color[, thickness=1]])
在图像上绘制从 (x0, y0) 到 (x1, y1) 的箭头。参数可以分别传入 x0, y0, x1, y1，也可以作为
元组 (x0, y0, x1, y1) 一起传递。
color: 表示颜色的 RGB888 元组，适用于灰度或 RGB565 图像，默认为白色。对于灰度图像，还
可以传递像素值（范围 0-255）；对于 RGB565 图像，可以传递字节翻转的 RGB565 值。
thickness: 控制箭头线条的像素宽度，默认为 1。
该方法返回图像对象，允许通过链式调用其他方法。
不支持压缩图像和 Bayer 格式图像。
# Import required modules
# 导入所需的模块
import time, os, urandom, sys, math
# Import display and media related modules
# 导入显示和媒体相关模块
from media.display import *
from media.media import *
# Define display resolution constants
```

### 第2页

```
# 创建白色背景的主图像
img = image.Image(DISPLAY_WIDTH, DISPLAY_HEIGHT, image.ARGB8888)
img.clear()
img.draw_rectangle(0, 0, DISPLAY_WIDTH, DISPLAY_HEIGHT,color=
(255,255,255),fill=True)
# Initialize display with ST7701 driver
# 使用ST7701驱动初始化显示器
Display.init(Display.ST7701, width = DISPLAY_WIDTH, height = DISPLAY_HEIGHT,
to_ide = True)
# Initialize media manager
# 初始化媒体管理器
MediaManager.init()
# 中央主要箭头，象征前进方向
img.draw_arrow(320, 200, 400, 200, color=(0, 191, 255), thickness=5) #
# 辅助箭头，增加层次感
img.draw_arrow(300, 180, 380, 180, color=(135, 206, 235), thickness=3)
# 浅天蓝色
img.draw_arrow(340, 220, 420, 220, color=(135, 206, 235), thickness=3)
# 浅天蓝色
# 对角线箭头，增加动感
```

### 第3页

```
except BaseException as e:
print(f"Exception {e}")
# Cleanup and deinitialize display
# 清理并反初始化显示器
Display.deinit()
os.exitpoint(os.EXITPOINT_ENABLE_SLEEP)
time.sleep_ms(100)
# Release media resources
# 释放媒体资源
MediaManager.deinit()
if __name__ == "__main__":
# Enable exit points and run display test
# 启用退出点并运行显示测试
os.exitpoint(os.EXITPOINT_ENABLE)
display_test()
例程运行效果
```


## 绘制十字准心

**页数:** 3

### 第1页

```
绘制十字准心
绘制十字准心
API 文档
例程运行效果
本节我们介绍绘制十字准心的draw_cross()方法
API 文档
image.draw_cross(x, y[, color[, size=5[, thickness=1]]])
在图像上绘制一个十字标记。参数可以分别传入 x, y，也可以作为元组 (x, y) 一起传递。
color: 表示颜色的 RGB888 元组，适用于灰度或 RGB565 图像，默认为白色。对于灰度图像，还
可以传递像素值（范围 0-255）；对于 RGB565 图像，可以传递字节翻转的 RGB565 值。
size: 控制十字标记的大小，默认为 5。
thickness: 控制十字线条的像素宽度，默认为 1。
该方法返回图像对象，允许通过链式调用其他方法。
不支持压缩图像和 Bayer 格式图像。
# Import required modules
# 导入所需的模块
import time, os, urandom, sys, math
# Import display and media related modules
# 导入显示和媒体相关模块
from media.display import *
```

### 第2页

```
img = image.Image(DISPLAY_WIDTH, DISPLAY_HEIGHT, image.ARGB8888)
img.clear()
img.draw_rectangle(0, 0, DISPLAY_WIDTH, DISPLAY_HEIGHT,color=
(255,255,255),fill=True)
# Initialize display with ST7701 driver
# 使用ST7701驱动初始化显示器
Display.init(Display.ST7701, width = DISPLAY_WIDTH, height = DISPLAY_HEIGHT,
to_ide = True)
# Initialize media manager
# 初始化媒体管理器
MediaManager.init()
# 中心大十字 - 坐标调整为居中
img.draw_cross(320, 240, color=(0, 191, 255), size=40, thickness=3)
# 内圈小十字环绕 - 坐标调整为居中
for i in range(8):
angle = i * (360 / 8) # 均匀分布在圆周上
x = int(320 + 50 * math.cos(math.radians(angle)))
y = int(240 + 50 * math.sin(math.radians(angle)))
img.draw_cross(x, y, color=(135, 206, 235), size=15, thickness=2)
# 外圈更小的十字 - 坐标调整为居中
```

### 第3页

```
MediaManager.deinit()
if __name__ == "__main__":
# Enable exit points and run display test
# 启用退出点并运行显示测试
os.exitpoint(os.EXITPOINT_ENABLE)
display_test()
例程运行效果
可以看到，我们在屏幕的中心使用不同大小和不同色调的十字准心来构建一个放射状绘制了一个图形
```


## 绘制文字

**页数:** 3

### 第1页

```
API 文档
draw_string_advanced
draw_string
例程运行效果
本节我们介绍绘制文字的draw_string_advanced方法
API 文档
【推荐使用】
draw_string_advanced
增强版 draw_string，支持中文显示，并允许用户通过 font 参数自定义字体。
image.draw_string_advanced(x, y, char_size, str, [color, font])
【不推荐使用】
draw_string
image.draw_string(x, y, text[, color[, scale=1[, x_spacing=0[, y_spacing=0[,
mono_space=True]]]]])
从图像的 (x, y) 位置开始绘制 8x10 大小的文本。参数可以分别传入 x, y，也可以作为元组 (x,
y) 一起传递。
text: 要绘制的字符串，换行符 \n、\r 或 \r\n 用于将光标移动到下一行。
color: 表示颜色的 RGB888 元组，适用于灰度或 RGB565 图像，默认为白色。对于灰度图像，还
可以传递像素值（范围 0-255）；对于 RGB565 图像，可以传递字节翻转的 RGB565 值。
scale: 控制文本的缩放比例，默认为 1。只能为整数。
```

### 第2页

```
# Import required modules
# 导入所需的模块
import time, os, urandom, sys, math
# Import display and media related modules
# 导入显示和媒体相关模块
from media.display import *
from media.media import *
# Define display resolution constants
# 定义显示分辨率常量
DISPLAY_WIDTH = 640
DISPLAY_HEIGHT = 480
def display_test():
Function to test display functionality
测试显示功能的函数
# Create main background image with white color
# 创建白色背景的主图像
img = image.Image(DISPLAY_WIDTH, DISPLAY_HEIGHT, image.ARGB8888)
img.clear()
img.draw_rectangle(0, 0, DISPLAY_WIDTH, DISPLAY_HEIGHT,color=
(255,255,255),fill=True)
```

### 第3页

```
# 释放媒体资源
MediaManager.deinit()
if __name__ == "__main__":
# Enable exit points and run display test
# 启用退出点并运行显示测试
os.exitpoint(os.EXITPOINT_ENABLE)
display_test()
例程运行效果
可以看到，我们在屏幕的中心用直线绘制了一个“Hello World”和“你好，世界！”的字符串
```


## 绘制关键点

**页数:** 5

### 第1页

```
什么是关键点？
API 文档
例程运行效果
本节我们介绍绘制关键点的draw_keypoints方法
代码位于 [源码汇总 / 03.Drawing / 07.keypoints_drawing.py]
什么是关键点？
这里的关键点（keypoints）是指图像中的特征点，通常是图像中比较显著或者独特的点，具体来说：
特征点的特性：
这些点通常是图像中的角点、边缘交叉点等具有显著特征的位置
它们在图像的不同视角下都容易被识别
这些点的周围像素值变化较大，使其具有独特性
实际应用中的关键点可能是：
纹理丰富区域的特征点
图案中的显著交叉点
物体轮廓上的重要点
由于寻找关键点对性能消耗较大，所以我们减少了识别的区域，只识别屏幕最中心的部分的关键点
API 文档
image.find_keypoints([roi[, threshold=20[, normalized=False[, scale_factor=1.5[,
max_keypoints=100[, corner_detector=image.CORNER_AGAST]]]]]])
该函数从指定的 ROI 元组 (x, y, w, h) 中提取 ORB 关键点。您可以使用
```

### 第2页

```
roi 是感兴趣区域的矩形元组 (x, y, w, h)。若未指定，默认 ROI 为整个图像。操作范围仅限
于该区域内的像素。
threshold 控制提取关键点的数量（取值范围为 0-255）。对于默认的 AGAST 角点检测器，该值
应设为约 20；对于 FAST 角点检测器，该值应设为约 60 至 80。阈值越低，提取的角点越多。
normalized 是布尔值。若为 True，则在多分辨率下关闭关键点提取。若您不关心处理扩展问
题，且希望算法运行更快，则将其设置为 True。
scale_factor 是一个大于 1.0 的浮点数。较高的比例因子运行速度较快，但图像匹配效果相对较
差。理想值介于 1.35 和 1.5 之间。
max_keypoints 是关键点对象能够容纳的最大关键点数量。若关键点对象过大导致内存问题，请
适当降低该值。
corner_detector 是提取关键点所使用的角点检测器算法。可选值为 image.CORNER_FAST 或
image.CORNER_AGAST。FAST 角点检测器速度较快，但准确度较低。
注意： 此方法仅支持灰度图像。
image.draw_keypoints(keypoints[, color[, size=10[, thickness=1[, fill=False]]]])
在图像上绘制特征点。
color：指定颜色，适用于灰度或 RGB565 图像。默认为白色。对于灰度图像，可以传递灰度值
（0-255）；对于 RGB565 图像，可以传递反向字节序的 RGB565 值。
size：控制特征点的大小。
thickness：控制线条的粗细（以像素为单位）。
fill：如果为 True，则填充特征点。
```

### 第3页

```
# Configure channel 1 output format to 640x480 RGB565
# 配置通道1输出格式为640x480 RGB565
sensor.set_framesize(width=640, height=480, chn=CAM_CHN_ID_1)
sensor.set_pixformat(Sensor.RGB565, chn=CAM_CHN_ID_1)
sensor.set_framesize(width=640, height=480, chn=CAM_CHN_ID_0)
sensor.set_pixformat(Sensor.GRAYSCALE, chn=CAM_CHN_ID_0)
return sensor
def main():
Main function to run camera preview
运行摄像头预览的主函数
sensor = None
roi = (220, 140, 200, 200) # 从(110,70)开始，宽高都是100像素
# Initialize camera sensor
# 初始化摄像头传感器
sensor = init_sensor()
# Initialize virtual display with 640x480 resolution
# 初始化640x480分辨率的虚拟显示
Display.init(Display.VIRT, width=640, height=480, to_ide=True)
# Initialize media management
# 初始化媒体管理
```

### 第4页

```
size=8, # 特征点大小
thickness=4, # 线条粗细
fill=True # 填充特征点
# Display captured frame
# 显示捕获的帧
Display.show_image(img)
except KeyboardInterrupt:
print("User interrupted the program")
print("用户中断了程序")
except Exception as e:
print(f"An error occurred: {str(e)}")
print(f"发生错误: {str(e)}")
finally:
# Cleanup section
# 清理部分
# Stop sensor if initialized
# 如果传感器已初始化则停止
if isinstance(sensor, Sensor):
sensor.stop()
# Deinitialize display
```


## 圆形检测

**页数:** 5

### 第1页

```
例程实验效果简介
圆形检测函数
find_rects
例程实验效果简介
本节例程代码位于：【源码汇总 / 04.Detecting / 03.find_circles.py】
我们用CanMV IDE打开例程代码，将K230用usb连接到电脑上
点击CanMV IDE左下角的运行按钮，
将K230的摄像头对准线段
可以看到屏幕上会标记出画面中的圆形（如果没有屏幕就看帧缓冲区）
【K230识别结果】
```

### 第2页

```
本节我们要用的的外设主要是摄像头模块
线段检测由 K230中的 find_circles() 方法实现，该方法属于image模块
import time, os, sys
from media.sensor import *
from media.display import *
from media.media import *
# 设置图像捕获分辨率 / Set picture capture resolution
PICTURE_WIDTH = 400
PICTURE_HEIGHT = 240
# 显示模式："VIRT"用于无屏幕情况，"LCD"用于有屏幕情况
# Display mode: "VIRT" for virtual display, "LCD" for physical screen
DISPLAY_MODE = "LCD"
# 根据显示模式设置显示分辨率 / Set display resolution based on mode
if DISPLAY_MODE == "VIRT":
# 虚拟显示器模式(1920x1080) / Virtual display mode
DISPLAY_WIDTH = ALIGN_UP(1920, 16) # 确保宽度16字节对齐 / Ensure width is 16-
byte aligned
DISPLAY_HEIGHT = 1080
elif DISPLAY_MODE == "LCD":
DISPLAY_WIDTH = 640
```

### 第3页

```
def init_sensor():
"""初始化传感器 / Initialize sensor"""
sensor = Sensor(id=2)
sensor.reset()
sensor.set_framesize(width=PICTURE_WIDTH, height=PICTURE_HEIGHT,
chn=CAM_CHN_ID_0)
sensor.set_pixformat(Sensor.RGB565, chn=CAM_CHN_ID_0)
return sensor
def init_display():
"""初始化显示器 / Initialize display"""
if DISPLAY_MODE == "VIRT":
Display.init(Display.VIRT, width=DISPLAY_WIDTH, height=DISPLAY_HEIGHT,
fps=60)
elif DISPLAY_MODE == "LCD":
Display.init(Display.ST7701, width=DISPLAY_WIDTH, height=DISPLAY_HEIGHT,
to_ide=True)
def process_circles(img, circles):
"""处理检测到的圆形 / Process detected circles"""
print("【圆形信息 / Circle Statistics Start】")
for i, circle in enumerate(circles):
```

### 第4页

```
print(f"发生错误 / Error occurred: {e}")
finally:
# 清理资源 / Cleanup resources
if 'sensor' in locals() and isinstance(sensor, Sensor):
sensor.stop()
Display.deinit()
os.exitpoint(os.EXITPOINT_ENABLE_SLEEP)
time.sleep_ms(100)
MediaManager.deinit()
if __name__ == "__main__":
main()
支持两种显示模式：虚拟显示器(VIRT, 1920x1080)和LCD屏幕(640x480)
根据选择的显示模式设置相应的显示分辨率
核心功能函数
init_sensor(): 初始化摄像头传感器，设置图像分辨率和格式
init_display(): 根据显示模式初始化显示设备
process_circles(): 处理检测到的圆形，在图像上绘制并输出信息
持续捕获图像
在图像中检测圆形
在检测到的圆形位置绘制蓝色圆圈
```


## LVGL

**页数:** 995

### 第1页

```
LVGL Documentation 8.3
LVGL community
May 06, 2024
```

### 第2页

```
CONTENTS
1 Introduction 2
1.1 Keyfeatures . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 2
1.2 Requirements . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
1.3 License . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
1.4 Repositorylayout . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
1.5 Releasepolicy. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
1.6 FAQ . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4
2 Examples 8
2.1 Getstarted . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8
2.2 Styles . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 13
2.3 Animations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 30
2.4 Events. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 40
2.5 Layouts . . . . . . . 
```

### 第3页

```
5.6 Layers. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 378
5.7 Events. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 380
5.8 Inputdevices . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 388
5.9 Displays . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 398
5.10 Colors . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 404
5.11 Fonts . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 413
5.12 Images . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 420
5.13 Filesystem . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 433
5.14 Animations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 441
5.15 Timers . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 461
5.16 Drawing. . . . . . . . . . . . .
```

### 第4页

```
11.5 v8.3.73May2023 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 902
11.6 v8.3.63April2023 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 903
11.7 v8.3.57February2023 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 904
11.8 v8.3.415December2022 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 904
11.9 v8.3.306October2022 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 905
11.10 v8.3.227September2022 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 905
11.11 v8.3.125July2022 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 906
11.12 v8.3.06July2022 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 907
11.13 v8.2.031January2022 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 915
11.14 v8.1.010November2021 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 922
11.15 v8.0.2(16.07.2021). . . . . . . . . . . . . . . . . . . . . . . . . 
```

### 第5页

```
LVGLDocumentation8.3
PDFversion: LVGL.pdf
CONTENTS 1
```

### 第6页

```
CHAPTER
INTRODUCTION
LVGL(LightandVersatileGraphicsLibrary)isafreeandopen-sourcegraphicslibraryprovidingeverythingyouneed
tocreateanembeddedGUIwitheasy-to-usegraphicalelements,beautifulvisualeffectsandalowmemoryfootprint.
1.1 Key features
• Powerfulbuildingblockssuchasbuttons,charts,lists,sliders,images,etc.
• Advancedgraphicswithanimations,anti-aliasing,opacity,smoothscrolling
• Variousinputdevicessuchastouchpad,mouse,keyboard,encoder,etc.
• Multi-languagesupportwithUTF-8encoding
• Multi-displaysupport,i.e. usemultipleTFT,monochromedisplayssimultaneously
• FullycustomizablegraphicelementswithCSS-likestyles
• Hardwareindependent: usewithanymicrocontrollerordisplay
• Scalable: abletooperatewithlittlememory(64kBFlash,16kBRAM)
• OS,externalmemoryandGPUaresupportedbutnotrequired
• Singleframebufferoperationevenwithadvancedgraphiceffects
• WritteninCformaximalcompatibility(C++compatible)
• SimulatortostartembeddedGUIdesignonaPCwithoutembeddedhardware
• BindingtoMicroPython
• Tutorials,examples,themesforrapidGUIdesign
• DocumentationisavailableonlineandasPDF
```




共 158 个 PDF


## 18.多主控通讯（另购）\Arduino-K230\1.arduino_k230颜色识别\arduino_k230颜色识别.pdf

**页数:** 5

### 第1页

```
arduino_k230颜色识别
arduino_k230颜色识别
k230和arduino通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和arduino通信
1. 实验前提
本教程使用的是arduino，对应例程路径为【14.export\arduino-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
Serial.print("pto error:pto_head=0x");
Serial.print(pto_head, HEX);
Serial.print(" , pto_tail=0x");
Serial.println(pto_tail, HEX);
return;
```

### 第3页

```
values[i] = Pto_Char_To_Int((char*)data_buf+field_index[i]+1);
uint8_t pto_len = values[0];
if (pto_len != num)
Serial.print("pto_len error:");
Serial.print(pto_len);
Serial.print(" , data_len:");
Serial.println(num);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
```

### 第4页

```
2. arduino上传例程的代码（注意如果上传失败，把连接k230的arduino上的RXD接线先断开，上传
成功后在插回去）
```


## 18.多主控通讯（另购）\Arduino-K230\10.arduino_k230跌倒检测\arduino_k230跌倒检测.pdf

**页数:** 5

### 第1页

```
arduino_k230跌倒检测
arduino_k230跌倒检测
k230和arduino通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和arduino通信
1. 实验前提
本教程使用的是arduino，对应例程路径为【14.export\arduino-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
Serial.print("pto error:pto_head=0x");
Serial.print(pto_head, HEX);
Serial.print(" , pto_tail=0x");
Serial.println(pto_tail, HEX);
return;
```

### 第3页

```
if (i == 6)
memcpy(msg, (char*)data_buf+field_index[i]+1, field_index[i+1]-
field_index[i]);
values[i] = Pto_Char_To_Int((char*)data_buf+field_index[i]+1);
uint8_t pto_len = values[0];
if (pto_len != num)
Serial.print("pto_len error:");
Serial.print(pto_len);
Serial.print(" , data_len:");
Serial.println(num);
```

### 第4页

```
w：是识别出来框的宽度
h：是识别出来框的长度
state：是识别的状态，检测到跌倒状态是“Fall”，检测到未跌倒状态是“NoFall”
score：是跌倒状态的分数
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
2. arduino上传例程的代码（注意如果上传失败，把连接k230的arduino上的RXD接线先断开，上传
成功后在插回去）
```


## 18.多主控通讯（另购）\Arduino-K230\11.arduino_k230手掌检测\arduino_k230手掌检测.pdf

**页数:** 5

### 第1页

```
arduino_k230手掌检测
arduino_k230手掌检测
k230和arduino通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和arduino通信
1. 实验前提
本教程使用的是arduino，对应例程路径为【14.export\arduino-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
Serial.print("pto error:pto_head=0x");
Serial.print(pto_head, HEX);
Serial.print(" , pto_tail=0x");
Serial.println(pto_tail, HEX);
return;
```

### 第3页

```
values[i] = Pto_Char_To_Int((char*)data_buf+field_index[i]+1);
uint8_t pto_len = values[0];
if (pto_len != num)
Serial.print("pto_len error:");
Serial.print(pto_len);
Serial.print(" , data_len:");
Serial.println(num);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
```

### 第4页

```
2. arduino上传例程的代码（注意如果上传失败，把连接k230的arduino上的RXD接线先断开，上传
成功后在插回去）
```


## 18.多主控通讯（另购）\Arduino-K230\12.arduino_k230手势识别\arduino_k230手势识别.pdf

**页数:** 5

### 第1页

```
arduino_k230手势识别
arduino_k230手势识别
k230和arduino通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和arduino通信
1. 实验前提
本教程使用的是arduino，对应例程路径为【14.export\arduino-K230\12.Arduino_k230_gesture】。
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
Serial.print("pto error:pto_head=0x");
Serial.print(pto_head, HEX);
Serial.print(" , pto_tail=0x");
Serial.println(pto_tail, HEX);
return;
```

### 第3页

```
if (i == 2)
memcpy(msg, (char*)data_buf+field_index[i]+1, values[0]-
field_index[i]-2);
values[i] = Pto_Char_To_Int((char*)data_buf+field_index[i]+1);
uint8_t pto_len = values[0];
if (pto_len != num)
Serial.print("pto_len error:");
Serial.print(pto_len);
Serial.print(" , data_len:");
Serial.println(num);
```

### 第4页

```
2. arduino上传例程的代码（注意如果上传失败，把连接k230的arduino上的RXD接线先断开，上传
成功后在插回去）
```


## 18.多主控通讯（另购）\Arduino-K230\13.arduino_k230OCR字符识别\arduino_k230OCR字符识别.pdf

**页数:** 5

### 第1页

```
arduino_k230OCR字符识别
arduino_k230OCR字符识别
k230和arduino通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和arduino通信
1. 实验前提
本教程使用的是arduino，对应例程路径为【14.export\arduino-K230\13.Arduino_k230_ocr_rec】。
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
Serial.print("pto error:pto_head=0x");
Serial.print(pto_head, HEX);
Serial.print(" , pto_tail=0x");
Serial.println(pto_tail, HEX);
return;
```

### 第3页

```
if (i == 2)
memcpy(msg, (char*)data_buf+field_index[i]+1, values[0]-
field_index[i]-2);
values[i] = Pto_Char_To_Int((char*)data_buf+field_index[i]+1);
uint8_t pto_len = values[0];
if (pto_len != num)
Serial.print("pto_len error:");
Serial.print(pto_len);
Serial.print(" , data_len:");
Serial.println(num);
```

### 第4页

```
2. arduino上传例程的代码（注意如果上传失败，把连接k230的arduino上的RXD接线先断开，上传
成功后在插回去）
```


## 18.多主控通讯（另购）\Arduino-K230\14.arduino_k230物体检测\arduino_k230物体检测.pdf

**页数:** 5

### 第1页

```
arduino_k230物体检测
arduino_k230物体检测
k230和arduino通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和arduino通信
1. 实验前提
本教程使用的是arduino，对应例程路径为【14.export\arduino-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
Serial.print("pto error:pto_head=0x");
Serial.print(pto_head, HEX);
Serial.print(" , pto_tail=0x");
Serial.println(pto_tail, HEX);
return;
```

### 第3页

```
if (i == 6)
memcpy(msg, (char*)data_buf+field_index[i]+1, values[0]-
field_index[i]-2);
values[i] = Pto_Char_To_Int((char*)data_buf+field_index[i]+1);
uint8_t pto_len = values[0];
if (pto_len != num)
Serial.print("pto_len error:");
Serial.print(pto_len);
Serial.print(" , data_len:");
Serial.println(num);
```

### 第4页

```
h：是识别出来框的长度
msg：是物体的类型
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
2. arduino上传例程的代码（注意如果上传失败，把连接k230的arduino上的RXD接线先断开，上传
成功后在插回去）
```


## 18.多主控通讯（另购）\Arduino-K230\15.arduino_k230目标跟踪\arduino_k230目标跟踪.pdf

**页数:** 6

### 第1页

```
arduino_k230目标跟踪
arduino_k230目标跟踪
k230和arduino通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和arduino通信
1. 实验前提
本教程使用的是arduino，对应例程路径为【14.export\arduino-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
Serial.print("pto error:pto_head=0x");
Serial.print(pto_head, HEX);
Serial.print(" , pto_tail=0x");
Serial.println(pto_tail, HEX);
return;
```

### 第3页

```
values[i] = Pto_Char_To_Int((char*)data_buf+field_index[i]+1);
uint8_t pto_len = values[0];
if (pto_len != num)
Serial.print("pto_len error:");
Serial.print(pto_len);
Serial.print(" , data_len:");
Serial.println(num);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
```

### 第4页

```
K230在开机时，画面中会出现一个绿色方框，请将绿框对准要跟踪的目标，（这里以超声波为例），等
待几秒，当绿框变为红框时，说明已检测到目标，此时移动目标物体，可以看到红框也会跟着动。
```


## 18.多主控通讯（另购）\Arduino-K230\16.arduino_k230自学习物体识别\arduino_k230自学习物体识别.pdf

**页数:** 5

### 第1页

```
arduino_k230自学习物体识别
arduino_k230自学习物体识别
k230和arduino通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和arduino通信
1. 实验前提
本教程使用的是arduino，对应例程路径为【14.export\arduino-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
Serial.print("pto error:pto_head=0x");
Serial.print(pto_head, HEX);
Serial.print(" , pto_tail=0x");
Serial.println(pto_tail, HEX);
return;
```

### 第3页

```
if (i == 2)
memcpy(msg, (char*)data_buf+field_index[i]+1, field_index[i+1]-
field_index[i]);
values[i] = Pto_Char_To_Int((char*)data_buf+field_index[i]+1);
uint8_t pto_len = values[0];
if (pto_len != num)
Serial.print("pto_len error:");
Serial.print(pto_len);
Serial.print(" , data_len:");
Serial.println(num);
```

### 第4页

```
K230在开机时，画面中会出现一个紫色方框，请将紫框对准要学习的物体，总共有两个物体，根据屏幕
提示操作学习两个物体。
两个物体都学习完毕后，紫框中如果出现对应的物体，则会显示物体名称和分数。
2. arduino上传例程的代码（注意如果上传失败，把连接k230的arduino上的RXD接线先断开，上传
成功后在插回去）
```


## 18.多主控通讯（另购）\Arduino-K230\17.arduino_k230车牌识别\arduino_k230车牌识别.pdf

**页数:** 6

### 第1页

```
arduino_k230车牌识别
arduino_k230车牌识别
k230和arduino通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和arduino通信
1. 实验前提
本教程使用的是arduino，对应例程路径为【14.export\arduino-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
Serial.print("pto error:pto_head=0x");
Serial.print(pto_head, HEX);
Serial.print(" , pto_tail=0x");
Serial.println(pto_tail, HEX);
return;
```

### 第3页

```
if (i == 2)
memcpy(msg, (char*)data_buf+field_index[i]+1, values[0]-
field_index[i]-2);
values[i] = Pto_Char_To_Int((char*)data_buf+field_index[i]+1);
uint8_t pto_len = values[0];
if (pto_len != num)
Serial.print("pto_len error:");
Serial.print(pto_len);
Serial.print(" , data_len:");
Serial.println(num);
```

### 第4页

```
2. arduino上传例程的代码（注意如果上传失败，把连接k230的arduino上的RXD接线先断开，上传
成功后在插回去）
3. 串口助手设置成如图的界面
```


## 18.多主控通讯（另购）\Arduino-K230\2.arduino_k230条形码识别\arduino_k230条形码识别.pdf

**页数:** 5

### 第1页

```
arduino_k230条形码识别
arduino_k230条形码识别
k230和arduino通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和arduino通信
1. 实验前提
本教程使用的是arduino 对应例程路径为【14.export\arduino-K230\2.Arduino_k230_barcode】。
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL)) {
Serial.print("pto error:pto_head=0x");
Serial.print(pto_head, HEX);
Serial.print(" , pto_tail=0x");
Serial.println(pto_tail, HEX);
return;
```

### 第3页

```
if (i == 6)
memcpy(msg, (char*)data_buf+field_index[i]+1, values[0]-
field_index[i]-2);
values[i] = Pto_Char_To_Int((char*)data_buf+field_index[i]+1);
uint8_t pto_len = values[0];
if (pto_len != num)
Serial.print("pto_len error:");
Serial.print(pto_len);
Serial.print(" , data_len:");
Serial.println(num);
```

### 第4页

```
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
2. arduino上传例程的代码（注意如果上传失败，把连接k230的arduino上的RXD接线先断开，上传
成功后在插回去）
```


## 18.多主控通讯（另购）\Arduino-K230\3.arduino_k230二维码识别\arduino_k230二维码识别.pdf

**页数:** 5

### 第1页

```
stm32_k230二维码识别
stm32_k230二维码识别
k230和stm32通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和stm32通信
1. 实验前提
本教程使用的是arduino，对应例程路径为【14.export\arduino-K230\3.Arduino_k230_qrcode】。
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
Serial.print("pto error:pto_head=0x");
Serial.print(pto_head, HEX);
Serial.print(" , pto_tail=0x");
Serial.println(pto_tail, HEX);
return;
```

### 第3页

```
if (i == 6)
memcpy(msg, (char*)data_buf+field_index[i]+1, values[0]-
field_index[i]-2);
values[i] = Pto_Char_To_Int((char*)data_buf+field_index[i]+1);
uint8_t pto_len = values[0];
if (pto_len != num)
Serial.print("pto_len error:");
Serial.print(pto_len);
Serial.print(" , data_len:");
Serial.println(num);
```

### 第4页

```
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
2. arduino上传例程的代码（注意如果上传失败，把连接k230的arduino上的RXD接线先断开，上传
成功后在插回去）
```


## 18.多主控通讯（另购）\Arduino-K230\4.arduino_k230Apriltag码识别\arduino_k230Apriltag码识别.pdf

**页数:** 5

### 第1页

```
arduino_k230Apriltag码识别
arduino_k230Apriltag码识别
k230和arduino通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和arduino通信
1. 实验前提
本教程使用的是arduino，对应例程路径为【14.export\arduino-K230\4.Arduino_k230_apriltag】。
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
Serial.print("pto error:pto_head=0x");
Serial.print(pto_head, HEX);
Serial.print(" , pto_tail=0x");
Serial.println(pto_tail, HEX);
return;
```

### 第3页

```
values[i] = Pto_Char_To_Int((char*)data_buf+field_index[i]+1);
uint8_t pto_len = values[0];
if (pto_len != num)
Serial.print("pto_len error:");
Serial.print(pto_len);
Serial.print(" , data_len:");
Serial.println(num);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
```

### 第4页

```
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
2. arduino上传例程的代码（注意如果上传失败，把连接k230的arduino上的RXD接线先断开，上传
成功后在插回去）
```


## 18.多主控通讯（另购）\Arduino-K230\5.arduino_k230DM码识别\arduino_k230DM码识别.pdf

**页数:** 5

### 第1页

```
arduino_k230DM码识别
arduino_k230DM码识别
k230和arduino通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和arduino通信
1. 实验前提
本教程使用的是arduino，对应例程路径为【14.export\arduino-K230\5.Arduino_k230_dmcode】。
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
Serial.print("pto error:pto_head=0x");
Serial.print(pto_head, HEX);
Serial.print(" , pto_tail=0x");
Serial.println(pto_tail, HEX);
return;
```

### 第3页

```
if (i == 6)
memcpy(msg, (char*)data_buf+field_index[i]+1, field_index[i+1]-
field_index[i]);
values[i] = Pto_Char_To_Int((char*)data_buf+field_index[i]+1);
uint8_t pto_len = values[0];
if (pto_len != num)
Serial.print("pto_len error:");
Serial.print(pto_len);
Serial.print(" , data_len:");
Serial.println(num);
```

### 第4页

```
w：是识别出来框的宽度
h：是识别出来框的长度
msg：是dm码的内容
degrees：是dm码的旋转角度
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
2. arduino上传例程的代码（注意如果上传失败，把连接k230的arduino上的RXD接线先断开，上传
成功后在插回去）
```


## 18.多主控通讯（另购）\Arduino-K230\6.arduino_k230人脸检测\arduino_k230人脸检测.pdf

**页数:** 5

### 第1页

```
arduino_k230人脸检测
arduino_k230人脸检测
k230和arduino通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和arduino通信
1. 实验前提
本教程使用的是arduino，对应例程路径为【14.export\arduino-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
Serial.print("pto error:pto_head=0x");
Serial.print(pto_head, HEX);
Serial.print(" , pto_tail=0x");
Serial.println(pto_tail, HEX);
return;
```

### 第3页

```
values[i] = Pto_Char_To_Int((char*)data_buf+field_index[i]+1);
uint8_t pto_len = values[0];
if (pto_len != num)
Serial.print("pto_len error:");
Serial.print(pto_len);
Serial.print(" , data_len:");
Serial.println(num);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
```

### 第4页

```
2. arduino上传例程的代码（注意如果上传失败，把连接k230的arduino上的RXD接线先断开，上传
成功后在插回去）
```


## 18.多主控通讯（另购）\Arduino-K230\7.arduino_k230注视方向\arduino_k230注视方向.pdf

**页数:** 5

### 第1页

```
arduino_k230注视方向
arduino_k230注视方向
k230和arduino通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和arduino通信
1. 实验前提
本教程使用的是arduino，对应例程路径为【14.export\arduino-K230\7.Arduino_k230_eye_gaze】。
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
Serial.print("pto error:pto_head=0x");
Serial.print(pto_head, HEX);
Serial.print(" , pto_tail=0x");
Serial.println(pto_tail, HEX);
return;
```

### 第3页

```
values[i] = Pto_Char_To_Int((char*)data_buf+field_index[i]+1);
uint8_t pto_len = values[0];
if (pto_len != num)
Serial.print("pto_len error:");
Serial.print(pto_len);
Serial.print(" , data_len:");
Serial.println(num);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
```

### 第4页

```
2. arduino上传例程的代码（注意如果上传失败，把连接k230的arduino上的RXD接线先断开，上传
成功后在插回去）
```


## 18.多主控通讯（另购）\Arduino-K230\8.arduino_k230人脸识别\arduino_k230人脸识别.pdf

**页数:** 5

### 第1页

```
arduino_k230人脸识别
arduino_k230人脸识别
k230和arduino通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和arduino通信
1. 实验前提
本教程使用的是arduino，对应例程路径为【14.export\arduino-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
Serial.print("pto error:pto_head=0x");
Serial.print(pto_head, HEX);
Serial.print(" , pto_tail=0x");
Serial.println(pto_tail, HEX);
return;
```

### 第3页

```
if (i == 6)
memcpy(msg, (char*)data_buf+field_index[i]+1, field_index[i+1]-
field_index[i]);
values[i] = Pto_Char_To_Int((char*)data_buf+field_index[i]+1);
uint8_t pto_len = values[0];
if (pto_len != num)
Serial.print("pto_len error:");
Serial.print(pto_len);
Serial.print(" , data_len:");
Serial.println(num);
```

### 第4页

```
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
name：是识别人的名称，如果是未注册则为‘unknown’
score：是识别人的分数
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
2. arduino上传例程的代码（注意如果上传失败，把连接k230的arduino上的RXD接线先断开，上传
```


## 18.多主控通讯（另购）\Arduino-K230\9.arduino_k230人体检测\arduino_k230人体检测.pdf

**页数:** 5

### 第1页

```
arduino_k230人体检测
arduino_k230人体检测
k230和arduino通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和arduino通信
1. 实验前提
本教程使用的是arduino，对应例程路径为【14.export\arduino-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
Serial.print("pto error:pto_head=0x");
Serial.print(pto_head, HEX);
Serial.print(" , pto_tail=0x");
Serial.println(pto_tail, HEX);
return;
```

### 第3页

```
values[i] = Pto_Char_To_Int((char*)data_buf+field_index[i]+1);
uint8_t pto_len = values[0];
if (pto_len != num)
Serial.print("pto_len error:");
Serial.print(pto_len);
Serial.print(" , data_len:");
Serial.println(num);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
```

### 第4页

```
2. arduino上传例程的代码（注意如果上传失败，把连接k230的arduino上的RXD接线先断开，上传
成功后在插回去）
```


## 18.多主控通讯（另购）\ESP32-K230\1.k230颜色识别\k230颜色识别.pdf

**页数:** 5

### 第1页

```
k230颜色识别
k230颜色识别
k230和ESP32S3通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和ESP32S3通信
1. 实验前提
本教程使用的是ESP32S3开发板，对应例程路径为【14.export\ESP32-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
printf("pto error:pto_head=0x%02x , pto_tail=0x%02x\n", pto_head,
pto_tail);
return;
uint8_t data_index = 1;
uint8_t field_index[PTO_BUF_LEN_MAX] = {0};
```

### 第3页

```
printf("pto_len error:%d , data_len:%d\n", pto_len, num);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
printf("pto_id error:%d, func_id:%d\n", pto_id, PTO_FUNC_ID);
return;
int x = values[2];
int y = values[3];
int w = values[4];
int h = values[5];
```

### 第4页

```
3. 串口助手设置成如图的界面，打开ESP32S3的串口。
4. 当K230摄像头画面识别到红色时，串口助手就会打印出k230传输给ESP32S3的信息。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
```


## 18.多主控通讯（另购）\ESP32-K230\10.k230跌倒检测\k230跌倒检测.pdf

**页数:** 5

### 第1页

```
k230跌倒检测
k230跌倒检测
k230和ESP32S3通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和ESP32S3通信
1. 实验前提
本教程使用的是ESP32S3开发板，对应例程路径为【14.export\ESP32-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
printf("pto error:pto_head=0x%02x , pto_tail=0x%02x\n", pto_head,
pto_tail);
return;
uint8_t data_index = 1;
uint8_t field_index[PTO_BUF_LEN_MAX] = {0};
```

### 第3页

```
values[i] = Pto_Char_To_Int((char*)data_buf+field_index[i]+1);
uint8_t pto_len = values[0];
if (pto_len != num)
printf("pto_len error:%d , data_len:%d\n", pto_len, num);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
printf("pto_id error:%d, func_id:%d\n", pto_id, PTO_FUNC_ID);
return;
int x = values[2];
```

### 第4页

```
2. ESP32S3烧录例程生成的bin文件。打开ESP32S3烧录工具，按照下图配置方式，点击【START】
按钮，将bin文件下载到ESP32S3开发板上。
```


## 18.多主控通讯（另购）\ESP32-K230\11.k230手掌检测\k230手掌检测.pdf

**页数:** 5

### 第1页

```
k230手掌检测
k230手掌检测
k230和ESP32S3通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和ESP32S3通信
1. 实验前提
本教程使用的是ESP32S3开发板，对应例程路径为【14.export\ESP32-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
printf("pto error:pto_head=0x%02x , pto_tail=0x%02x\n", pto_head,
pto_tail);
return;
uint8_t data_index = 1;
uint8_t field_index[PTO_BUF_LEN_MAX] = {0};
```

### 第3页

```
printf("pto_len error:%d , data_len:%d\n", pto_len, num);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
printf("pto_id error:%d, func_id:%d\n", pto_id, PTO_FUNC_ID);
return;
int x = values[2];
int y = values[3];
int w = values[4];
int h = values[5];
```

### 第4页

```
3. 串口助手设置成如图的界面，打开ESP32S3的串口。
4. 当K230摄像头画面识别到手掌时，串口助手就会打印出k230传输给ESP32S3的信息。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
```


## 18.多主控通讯（另购）\ESP32-K230\12.k230手势识别\k230手势识别.pdf

**页数:** 5

### 第1页

```
k230手势识别
k230手势识别
k230和ESP32S3通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和ESP32S3通信
1. 实验前提
本教程使用的是ESP32S3开发板，对应例程路径为【14.export\ESP32-K230\12_k230_gesture】。
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
printf("pto error:pto_head=0x%02x , pto_tail=0x%02x\n", pto_head,
pto_tail);
return;
uint8_t data_index = 1;
uint8_t field_index[PTO_BUF_LEN_MAX] = {0};
```

### 第3页

```
values[i] = Pto_Char_To_Int((char*)data_buf+field_index[i]+1);
uint8_t pto_len = values[0];
if (pto_len != num)
printf("pto_len error:%d , data_len:%d\n", pto_len, num);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
printf("pto_id error:%d, func_id:%d\n", pto_id, PTO_FUNC_ID);
return;
printf("gesture:'%s'\n", msg);
```

### 第4页

```
3. 串口助手设置成如图的界面，打开ESP32S3的串口。
4. 当K230摄像头画面识别到手掌，并且手掌做出对应手势时，串口助手就会打印出k230传输给
ESP32S3的信息。
gesture：是手势信息，向上‘UP’,向下‘DOWN’，向左‘LEFT’，向右‘RIGHT’，中间‘MIDDLE’
```


## 18.多主控通讯（另购）\ESP32-K230\13.k230OCR字符识别\k230OCR字符识别.pdf

**页数:** 5

### 第1页

```
k230OCR字符识别
k230OCR字符识别
k230和ESP32S3通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和ESP32S3通信
1. 实验前提
本教程使用的是ESP32S3开发板，对应例程路径为【14.export\ESP32-K230\13_k230_ocr_rec】。
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
printf("pto error:pto_head=0x%02x , pto_tail=0x%02x\n", pto_head,
pto_tail);
return;
uint8_t data_index = 1;
uint8_t field_index[PTO_BUF_LEN_MAX] = {0};
```

### 第3页

```
values[i] = Pto_Char_To_Int((char*)data_buf+field_index[i]+1);
uint8_t pto_len = values[0];
if (pto_len != num)
printf("pto_len error:%d , data_len:%d\n", pto_len, num);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
printf("pto_id error:%d, func_id:%d\n", pto_id, PTO_FUNC_ID);
return;
printf("ocr_rec:'%s'\n", msg);
```

### 第4页

```
3. 串口助手设置成如图的界面，打开ESP32S3的串口。
4. 当K230摄像头画面识别到字符，串口助手就会打印出k230传输给ESP32S3的信息。
msg：是ocr字符信息。
```


## 18.多主控通讯（另购）\ESP32-K230\14.k230物体检测\k230物体检测.pdf

**页数:** 5

### 第1页

```
k230物体检测
k230物体检测
k230和ESP32S3通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和ESP32S3通信
1. 实验前提
本教程使用的是ESP32S3开发板，对应例程路径为【14.export\ESP32-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
printf("pto error:pto_head=0x%02x , pto_tail=0x%02x\n", pto_head,
pto_tail);
return;
uint8_t data_index = 1;
uint8_t field_index[PTO_BUF_LEN_MAX] = {0};
```

### 第3页

```
values[i] = Pto_Char_To_Int((char*)data_buf+field_index[i]+1);
uint8_t pto_len = values[0];
if (pto_len != num)
printf("pto_len error:%d , data_len:%d\n", pto_len, num);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
printf("pto_id error:%d, func_id:%d\n", pto_id, PTO_FUNC_ID);
return;
int x = values[2];
```

### 第4页

```
2. ESP32S3烧录例程生成的bin文件。打开ESP32S3烧录工具，按照下图配置方式，点击【START】
按钮，将bin文件下载到ESP32S3开发板上。
```


## 18.多主控通讯（另购）\ESP32-K230\15.k230目标跟踪\k230目标跟踪.pdf

**页数:** 6

### 第1页

```
k230目标跟踪
k230目标跟踪
k230和ESP32S3通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和ESP32S3通信
1. 实验前提
本教程使用的是ESP32S3开发板，对应例程路径为【14.export\ESP32-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
printf("pto error:pto_head=0x%02x , pto_tail=0x%02x\n", pto_head,
pto_tail);
return;
uint8_t data_index = 1;
uint8_t field_index[PTO_BUF_LEN_MAX] = {0};
```

### 第3页

```
printf("pto_len error:%d , data_len:%d\n", pto_len, num);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
printf("pto_id error:%d, func_id:%d\n", pto_id, PTO_FUNC_ID);
return;
int x = values[2];
int y = values[3];
int w = values[4];
int h = values[5];
```

### 第4页

```
注意：请不要快速的移动待追踪的物体，否则会无法正确追踪
2. ESP32S3烧录例程生成的bin文件。打开ESP32S3烧录工具，按照下图配置方式，点击【START】
按钮，将bin文件下载到ESP32S3开发板上。
```


## 18.多主控通讯（另购）\ESP32-K230\16.k230自学习物体识别\k230自学习物体识别.pdf

**页数:** 5

### 第1页

```
k230自学习物体识别
k230自学习物体识别
k230和ESP32S3通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和ESP32S3通信
1. 实验前提
本教程使用的是ESP32S3开发板，对应例程路径为【14.export\ESP32-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
printf("pto error:pto_head=0x%02x , pto_tail=0x%02x\n", pto_head,
pto_tail);
return;
uint8_t data_index = 1;
uint8_t field_index[PTO_BUF_LEN_MAX] = {0};
```

### 第3页

```
values[i] = Pto_Char_To_Int((char*)data_buf+field_index[i]+1);
uint8_t pto_len = values[0];
if (pto_len != num)
printf("pto_len error:%d , data_len:%d\n", pto_len, num);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
printf("pto_id error:%d, func_id:%d\n", pto_id, PTO_FUNC_ID);
return;
float score = values[3]/100.0;
```

### 第4页

```
3. 串口助手设置成如图的界面，打开ESP32S3的串口。
4. 当K230摄像头画面识别到物体时，串口助手就会打印出k230传输给ESP32S3的信息。
category：是识别出来的名称
score：是分数
```


## 18.多主控通讯（另购）\ESP32-K230\17.k230车牌识别\k230车牌识别.pdf

**页数:** 5

### 第1页

```
k230车牌识别
k230车牌识别
k230和ESP32S3通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和ESP32S3通信
1. 实验前提
本教程使用的是ESP32S3开发板，对应例程路径为【14.export\ESP32-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
printf("pto error:pto_head=0x%02x , pto_tail=0x%02x\n", pto_head,
pto_tail);
return;
uint8_t data_index = 1;
uint8_t field_index[PTO_BUF_LEN_MAX] = {0};
```

### 第3页

```
values[i] = Pto_Char_To_Int((char*)data_buf+field_index[i]+1);
uint8_t pto_len = values[0];
if (pto_len != num)
printf("pto_len error:%d , data_len:%d\n", pto_len, num);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
printf("pto_id error:%d, func_id:%d\n", pto_id, PTO_FUNC_ID);
return;
printf("licence_rec:'%s'\n", msg);
```

### 第4页

```
3. 串口助手设置成如图的界面，打开ESP32S3的串口。
4. 当K230摄像头画面识别到字符，串口助手就会打印出k230传输给ESP32S3的信息。
licence_rec：msg是车牌字符信息。
```


## 18.多主控通讯（另购）\ESP32-K230\2.k230条形码识别\k230条形码识别.pdf

**页数:** 5

### 第1页

```
k230条形码识别
k230条形码识别
k230和ESP32S3通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和ESP32S3通信
1. 实验前提
本教程使用的是ESP32S3开发板，对应例程路径为【14.export\ESP32-K230\02_k230_barcode】。
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
printf("pto error:pto_head=0x%02x , pto_tail=0x%02x\n", pto_head,
pto_tail);
return;
uint8_t data_index = 1;
uint8_t field_index[PTO_BUF_LEN_MAX] = {0};
```

### 第3页

```
values[i] = Pto_Char_To_Int((char*)data_buf+field_index[i]+1);
uint8_t pto_len = values[0];
if (pto_len != num)
printf("pto_len error:%d , data_len:%d\n", pto_len, num);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
printf("pto_id error:%d, func_id:%d\n", pto_id, PTO_FUNC_ID);
return;
int x = values[2];
```

### 第4页

```
2. ESP32S3烧录例程生成的bin文件。打开ESP32S3烧录工具，按照下图配置方式，点击【START】
按钮，将bin文件下载到ESP32S3开发板上。
3. 串口助手设置成如图的界面，打开ESP32S3的串口。
4. 当K230摄像头画面识别到条形码时，串口助手就会打印出k230传输给ESP32S3的信息。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
```


## 18.多主控通讯（另购）\ESP32-K230\3.k230二维码识别\k230二维码识别.pdf

**页数:** 5

### 第1页

```
k230二维码识别
k230二维码识别
k230和ESP32S3通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和ESP32S3通信
1. 实验前提
本教程使用的是ESP32S3开发板，对应例程路径为【14.export\ESP32-K230\03_k230_qrcode】。
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
printf("pto error:pto_head=0x%02x , pto_tail=0x%02x\n", pto_head,
pto_tail);
return;
uint8_t data_index = 1;
uint8_t field_index[PTO_BUF_LEN_MAX] = {0};
```

### 第3页

```
values[i] = Pto_Char_To_Int((char*)data_buf+field_index[i]+1);
uint8_t pto_len = values[0];
if (pto_len != num)
printf("pto_len error:%d , data_len:%d\n", pto_len, num);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
printf("pto_id error:%d, func_id:%d\n", pto_id, PTO_FUNC_ID);
return;
int x = values[2];
```

### 第4页

```
2. ESP32S3烧录例程生成的bin文件。打开ESP32S3烧录工具，按照下图配置方式，点击【START】
按钮，将bin文件下载到ESP32S3开发板上。
3. 串口助手设置成如图的界面，打开ESP32S3的串口。
4. 当K230摄像头画面识别到二维码时，串口助手就会打印出k230传输给ESP32S3的信息。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
```


## 18.多主控通讯（另购）\ESP32-K230\4.k230Apriltag码识别\k230Apriltag码识别.pdf

**页数:** 5

### 第1页

```
k230Apriltag码识别
k230Apriltag码识别
k230和ESP32S3通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和ESP32S3通信
1. 实验前提
本教程使用的是ESP32S3开发板，对应例程路径为【14.export\ESP32-K230\04_k230_apriltag】。
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
printf("pto error:pto_head=0x%02x , pto_tail=0x%02x\n", pto_head,
pto_tail);
return;
uint8_t data_index = 1;
uint8_t field_index[PTO_BUF_LEN_MAX] = {0};
```

### 第3页

```
printf("pto_len error:%d , data_len:%d\n", pto_len, num);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
printf("pto_id error:%d, func_id:%d\n", pto_id, PTO_FUNC_ID);
return;
int x = values[2];
int y = values[3];
int w = values[4];
int h = values[5];
```

### 第4页

```
3. 串口助手设置成如图的界面，打开ESP32S3的串口。
4. 当K230摄像头画面识别到apriltag码时，串口助手就会打印出k230传输给ESP32S3的信息。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
id：是apriltag的标签编号
degrees：是 apriltag的旋转角度
```


## 18.多主控通讯（另购）\ESP32-K230\5.k230DM码识别\k230DM码识别.pdf

**页数:** 5

### 第1页

```
k230DM码识别
k230DM码识别
k230和ESP32S3通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和ESP32S3通信
1. 实验前提
本教程使用的是ESP32S3开发板，对应例程路径为【14.export\ESP32-K230\05_k230_dmcode】。
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
printf("pto error:pto_head=0x%02x , pto_tail=0x%02x\n", pto_head,
pto_tail);
return;
uint8_t data_index = 1;
uint8_t field_index[PTO_BUF_LEN_MAX] = {0};
```

### 第3页

```
values[i] = Pto_Char_To_Int((char*)data_buf+field_index[i]+1);
uint8_t pto_len = values[0];
if (pto_len != num)
printf("pto_len error:%d , data_len:%d\n", pto_len, num);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
printf("pto_id error:%d, func_id:%d\n", pto_id, PTO_FUNC_ID);
return;
int x = values[2];
```

### 第4页

```
2. ESP32S3烧录例程生成的bin文件。打开ESP32S3烧录工具，按照下图配置方式，点击【START】
按钮，将bin文件下载到ESP32S3开发板上。
```


## 18.多主控通讯（另购）\ESP32-K230\6.k230人脸检测\k230人脸检测.pdf

**页数:** 5

### 第1页

```
k230人脸检测
k230人脸检测
k230和ESP32S3通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和ESP32S3通信
1. 实验前提
本教程使用的是ESP32S3开发板，对应例程路径为【14.export\ESP32-K230\06_k230_face_detect】。
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
printf("pto error:pto_head=0x%02x , pto_tail=0x%02x\n", pto_head,
pto_tail);
return;
uint8_t data_index = 1;
uint8_t field_index[PTO_BUF_LEN_MAX] = {0};
```

### 第3页

```
printf("pto_len error:%d , data_len:%d\n", pto_len, num);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
printf("pto_id error:%d, func_id:%d\n", pto_id, PTO_FUNC_ID);
return;
int x = values[2];
int y = values[3];
int w = values[4];
int h = values[5];
```

### 第4页

```
3. 串口助手设置成如图的界面，打开ESP32S3的串口。
4. 当K230摄像头画面识别到人脸时，串口助手就会打印出k230传输给ESP32S3的信息。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
```


## 18.多主控通讯（另购）\ESP32-K230\7.k230注视方向\k230注视方向.pdf

**页数:** 5

### 第1页

```
k230注视方向
k230注视方向
k230和ESP32S3通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和ESP32S3通信
1. 实验前提
本教程使用的是ESP32S3开发板，对应例程路径为【14.export\ESP32-K230\07_k230_eye_gaze】。
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
printf("pto error:pto_head=0x%02x , pto_tail=0x%02x\n", pto_head,
pto_tail);
return;
uint8_t data_index = 1;
uint8_t field_index[PTO_BUF_LEN_MAX] = {0};
```

### 第3页

```
printf("pto_len error:%d , data_len:%d\n", pto_len, num);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
printf("pto_id error:%d, func_id:%d\n", pto_id, PTO_FUNC_ID);
return;
int x0 = values[2];
int y0 = values[3];
int x1 = values[4];
int y1 = values[5];
```

### 第4页

```
3. 串口助手设置成如图的界面，打开ESP32S3的串口。
4. 当K230摄像头画面识别到人脸时，串口助手就会打印出k230传输给ESP32S3的信息。
x0：是眼睛起始的横坐标
y0：是眼睛起始的纵坐标
x1：是注视方向的横坐标
y1：是注视方向的纵坐标
```


## 18.多主控通讯（另购）\ESP32-K230\8.k230人脸识别\k230人脸识别.pdf

**页数:** 5

### 第1页

```
k230人脸识别
k230人脸识别
k230和ESP32S3通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和ESP32S3通信
1. 实验前提
本教程使用的是ESP32S3开发板，对应例程路径为【14.export\ESP32-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
printf("pto error:pto_head=0x%02x , pto_tail=0x%02x\n", pto_head,
pto_tail);
return;
uint8_t data_index = 1;
uint8_t field_index[PTO_BUF_LEN_MAX] = {0};
```

### 第3页

```
values[i] = Pto_Char_To_Int((char*)data_buf+field_index[i]+1);
uint8_t pto_len = values[0];
if (pto_len != num)
printf("pto_len error:%d , data_len:%d\n", pto_len, num);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
printf("pto_id error:%d, func_id:%d\n", pto_id, PTO_FUNC_ID);
return;
int x = values[2];
```

### 第4页

```
2. ESP32S3烧录例程生成的bin文件。打开ESP32S3烧录工具，按照下图配置方式，点击【START】
按钮，将bin文件下载到ESP32S3开发板上。
```


## 18.多主控通讯（另购）\ESP32-K230\9.k230人体检测\k230人体检测.pdf

**页数:** 5

### 第1页

```
k230人体检测
k230人体检测
k230和ESP32S3通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和ESP32S3通信
1. 实验前提
本教程使用的是ESP32S3开发板，对应例程路径为【14.export\ESP32-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
printf("pto error:pto_head=0x%02x , pto_tail=0x%02x\n", pto_head,
pto_tail);
return;
uint8_t data_index = 1;
uint8_t field_index[PTO_BUF_LEN_MAX] = {0};
```

### 第3页

```
printf("pto_len error:%d , data_len:%d\n", pto_len, num);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
printf("pto_id error:%d, func_id:%d\n", pto_id, PTO_FUNC_ID);
return;
int x = values[2];
int y = values[3];
int w = values[4];
int h = values[5];
```

### 第4页

```
3. 串口助手设置成如图的界面，打开ESP32S3的串口。
4. 当K230摄像头画面识别到人体时，串口助手就会打印出k230传输给ESP32S3的信息。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
```


## 18.多主控通讯（另购）\Jetson-K230\1.k230颜色识别\k230颜色识别.pdf

**页数:** 4

### 第1页

```
k230颜色识别
k230颜色识别
k230和Jetson Orin通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和Jetson Orin通信
1. 实验前提
本教程使用的是Jetson Orin开发板，对应例程路径为【14.export\Jetson-
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 1
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
2. 将程序文件传入系统，并打开终端进入对应目录，再运行以下命令开启程序。
```

### 第4页

```

```


## 18.多主控通讯（另购）\Jetson-K230\10.k230跌倒检测\k230跌倒检测.pdf

**页数:** 4

### 第1页

```
k230跌倒检测
k230跌倒检测
k230和Jetson Orin通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和Jetson Orin通信
1. 实验前提
本教程使用的是Jetson Orin开发板，对应例程路径为【14.export\Jetson-
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 10
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
# print("rx:", data)
x, y, w, h, msg, score = parse_data(data.rstrip(b'\n'))
print("falldown:x:%d, y:%d, w:%d, h:%d, %s, %.2f" % (x, y, w, h, msg,
score))
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
state：是识别的状态，检测到跌倒状态是“Fall”，检测到未跌倒状态是“NoFall”
```

### 第4页

```

```


## 18.多主控通讯（另购）\Jetson-K230\11.k230手掌检测\k230手掌检测.pdf

**页数:** 4

### 第1页

```
k230手掌检测
k230手掌检测
k230和Jetson Orin通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和Jetson Orin通信
1. 实验前提
本教程使用的是Jetson Orin开发板，对应例程路径为【14.export\Jetson-
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 11
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
print("hand:x:%d, y:%d, w:%d, h:%d" % (x, y, w, h))
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
```


## 18.多主控通讯（另购）\Jetson-K230\12.k230手势识别\k230手势识别.pdf

**页数:** 4

### 第1页

```
k230手势识别
k230手势识别
k230和Jetson Orin通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和Jetson Orin通信
1. 实验前提
本教程使用的是Jetson Orin开发板，对应例程路径为【14.export\Jetson-
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 12
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
gesture：msg是手势信息，向上‘UP’,向下‘DOWN’，向左‘LEFT’，向右‘RIGHT’，中间‘MIDDLE’
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
2. 将程序文件传入系统，并打开终端进入对应目录，再运行以下命令开启程序。
python3 12_k230_gesture.py
3. 当K230摄像头画面识别到手掌，并且手掌做出对应手势时，终端会解析并打印出k230传输的信
gesture：是手势信息，向上‘UP’,向下‘DOWN’，向左‘LEFT’，向右‘RIGHT’，中间‘MIDDLE’
```


## 18.多主控通讯（另购）\Jetson-K230\13.k230OCR字符识别\k230OCR字符识别.pdf

**页数:** 4

### 第1页

```
k230OCR字符识别
k230OCR字符识别
k230和Jetson Orin通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和Jetson Orin通信
1. 实验前提
本教程使用的是Jetson Orin开发板，对应例程路径为【14.export\Jetson-
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 13
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
msg：是ocr字符信息。
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
2. 将程序文件传入系统，并打开终端进入对应目录，再运行以下命令开启程序。
python3 13_k230_ocr_rec.py
3. 当K230摄像头画面识别到字符，终端会解析并打印出k230传输的信息。
msg：是ocr字符信息。
```


## 18.多主控通讯（另购）\Jetson-K230\14.k230物体检测\k230物体检测.pdf

**页数:** 4

### 第1页

```
k230物体检测
k230物体检测
k230和Jetson Orin通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和Jetson Orin通信
1. 实验前提
本教程使用的是Jetson Orin开发板，对应例程路径为【14.export\Jetson-
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 14
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
msg：是物体的类型
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
```

### 第4页

```

```


## 18.多主控通讯（另购）\Jetson-K230\15.k230目标跟踪\k230目标跟踪.pdf

**页数:** 5

### 第1页

```
k230目标跟踪
k230目标跟踪
k230和Jetson Orin通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和Jetson Orin通信
1. 实验前提
本教程使用的是Jetson Orin开发板，对应例程路径为【14.export\Jetson-
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 15
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
print("tracker:x:%d, y:%d, w:%d, h:%d" % (x, y, w, h))
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
```

### 第4页

```
注意：请不要快速的移动待追踪的物体，否则会无法正确追踪
2. 将程序文件传入系统，并打开终端进入对应目录，再运行以下命令开启程序。
python3 15_k230_nano_tracker.py
3. 当K230摄像头画面识别到目标物体时，终端会解析并打印出k230传输的信息。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
```


## 18.多主控通讯（另购）\Jetson-K230\16.k230自学习物体识别\k230自学习物体识别.pdf

**页数:** 4

### 第1页

```
k230自学习物体识别
k230自学习物体识别
k230和Jetson Orin通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和Jetson Orin通信
1. 实验前提
本教程使用的是Jetson Orin开发板，对应例程路径为【14.export\Jetson-
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 16
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
category：是识别出来的名称
score：是分数
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
K230在开机时，画面中会出现一个紫色方框，请将紫框对准要学习的物体，总共有两个物体，根据屏幕
提示操作学习两个物体。
两个物体都学习完毕后，紫框中如果出现对应的物体，则会显示物体名称和分数。
```

### 第4页

```

```


## 18.多主控通讯（另购）\Jetson-K230\17.k230车牌识别\k230车牌识别.pdf

**页数:** 4

### 第1页

```
k230车牌识别
k230车牌识别
k230和Jetson Orin通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和Jetson Orin通信
1. 实验前提
本教程使用的是Jetson Orin开发板，对应例程路径为【14.export\Jetson-
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 17
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
licence_rec：msg是车牌字符信息。
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
2. 将程序文件传入系统，并打开终端进入对应目录，再运行以下命令开启程序。
python3 17_k230_licence_rec.py
3. 当K230摄像头画面识别到字符，终端会解析并打印出k230传输的信息。
licence_rec：msg是车牌字符信息。
```


## 18.多主控通讯（另购）\Jetson-K230\2.k230条形码识别\k230条形码识别.pdf

**页数:** 4

### 第1页

```
k230条形码识别
k230条形码识别
k230和Jetson Orin通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和Jetson Orin通信
1. 实验前提
本教程使用的是Jetson Orin开发板，对应例程路径为【14.export\Jetson-
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 2
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
msg：是条形码的内容
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
```

### 第4页

```

```


## 18.多主控通讯（另购）\Jetson-K230\3.k230二维码识别\k230二维码识别.pdf

**页数:** 4

### 第1页

```
k230二维码识别
k230二维码识别
k230和Jetson Orin通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和Jetson Orin通信
1. 实验前提
本教程使用的是Jetson Orin开发板，对应例程路径为【14.export\Jetson-
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 3
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
msg：是二维码的内容
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
```

### 第4页

```

```


## 18.多主控通讯（另购）\Jetson-K230\4.k230Apriltag码识别\k230Apriltag码识别.pdf

**页数:** 4

### 第1页

```
k230Apriltag码识别
k230Apriltag码识别
k230和Jetson Orin通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和Jetson Orin通信
1. 实验前提
本教程使用的是Jetson Orin开发板，对应例程路径为【14.export\Jetson-
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 4
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
print("apriltag:x:%d, y:%d, w:%d, h:%d, id:%d, degrees:%d" % (x, y, w,
h, id, degrees))
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
id：是apriltag的标签编号
degrees：是 apriltag的旋转角度
4. 实验现象
```

### 第4页

```

```


## 18.多主控通讯（另购）\Jetson-K230\5.k230DM码识别\k230DM码识别.pdf

**页数:** 4

### 第1页

```
k230DM码识别
k230DM码识别
k230和Jetson Orin通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和Jetson Orin通信
1. 实验前提
本教程使用的是Jetson Orin开发板，对应例程路径为【14.export\Jetson-
```

### 第2页

```
3. 主要代码讲解
import serial
import time
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 5
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
```

### 第3页

```
# print("rx:", data)
x, y, w, h, msg, degrees = parse_data(data.rstrip(b'\n'))
print("dmcode:x:%d, y:%d, w:%d, h:%d, msg:%s, degrees:%d" % (x, y, w, h,
msg, degrees))
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
msg：是dm码的内容
```

### 第4页

```

```


## 18.多主控通讯（另购）\Jetson-K230\6.k230人脸检测\k230人脸检测.pdf

**页数:** 4

### 第1页

```
k230人脸检测
k230人脸检测
k230和Jetson Orin通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和Jetson Orin通信
1. 实验前提
本教程使用的是Jetson Orin开发板，对应例程路径为【14.export\Jetson-
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 6
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
print("face:x:%d, y:%d, w:%d, h:%d" % (x, y, w, h))
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
```

### 第4页

```

```


## 18.多主控通讯（另购）\Jetson-K230\7.k230注视方向\k230注视方向.pdf

**页数:** 4

### 第1页

```
k230注视方向
k230注视方向
k230和Jetson Orin通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和Jetson Orin通信
1. 实验前提
本教程使用的是Jetson Orin开发板，对应例程路径为【14.export\Jetson-
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 7
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x0：是眼睛起始的横坐标
y0：是眼睛起始的纵坐标
x1：是注视方向的横坐标
y1：是注视方向的纵坐标
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
2. 将程序文件传入系统，并打开终端进入对应目录，再运行以下命令开启程序。
```

### 第4页

```

```


## 18.多主控通讯（另购）\Jetson-K230\8.k230人脸识别\k230人脸识别.pdf

**页数:** 4

### 第1页

```
k230人脸识别
k230人脸识别
k230和Jetson Orin通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和Jetson Orin通信
1. 实验前提
本教程使用的是Jetson Orin开发板，对应例程路径为【14.export\Jetson-
```

### 第2页

```
3. 主要代码讲解
import serial
import time
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 8
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
```

### 第3页

```
# print("rx:", data)
x, y, w, h, msg, score = parse_data(data.rstrip(b'\n'))
print("face recogition:x:%d, y:%d, w:%d, h:%d, msg:%s, score:%d" % (x,
y, w, h, msg, score))
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
name：是识别人的名称，如果是未注册则为‘unknown’
```

### 第4页

```

```


## 18.多主控通讯（另购）\Jetson-K230\9.k230人体检测\k230人体检测.pdf

**页数:** 4

### 第1页

```
k230人体检测
k230人体检测
k230和Jetson Orin通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和Jetson Orin通信
1. 实验前提
本教程使用的是Jetson Orin开发板，对应例程路径为【14.export\Jetson-
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 9
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
print("person:x:%d, y:%d, w:%d, h:%d" % (x, y, w, h))
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
```

### 第4页

```

```


## 18.多主控通讯（另购）\Microbit-K230\1.microbit_k230颜色识别\microbit_k230颜色识别.pdf

**页数:** 5

### 第1页

```
microbit_k230颜色识别
microbit_k230颜色识别
k230和microbit通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和microbit通信
1. 实验前提
本教程使用的是arduino，对应例程路径为【14.export\microbit-
```

### 第2页

```
3. 主要代码讲解
```

### 第3页

```
由代码可得，简单配置下串口并调用相关串口、K230的积木块进行数据获取。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
如果想要打开本教程的源码，请将本教程对应的microbit源码拖进浏览器的makecode在线编程网页里
面，在线编程网址：https://makecode.microbit.org/#
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
```

### 第4页

```
2. 找到本教程的hex程序，右击hex程序，将本教程的hex程序上传到microbit上
```


## 18.多主控通讯（另购）\Microbit-K230\10.microbit_k230跌倒检测\microbit_k230跌倒检测.pdf

**页数:** 5

### 第1页

```
microbit_k230跌倒检测
microbit_k230跌倒检测
k230和microbit通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和microbit通信
1. 实验前提
本教程使用的是microbit，对应例程路径为【14.export\arduino-
```

### 第2页

```
3. 主要代码讲解
由代码可得，简单配置下串口并调用相关串口、K230的积木块进行数据获取。
```

### 第3页

```
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
state：是识别的状态，检测到跌倒状态是“Fall”，检测到未跌倒状态是“NoFall”
score：是跌倒状态的分数
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
```

### 第4页

```
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到人体时，串口助手就会打印出k230传输给microbit的信息。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
```


## 18.多主控通讯（另购）\Microbit-K230\11.microbit_k230手掌检测\microbit_k230手掌检测.pdf

**页数:** 5

### 第1页

```
microbit_k230手掌检测
microbit_k230手掌检测
k230和microbit通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和microbit通信
1. 实验前提
本教程使用的是microbit，对应例程路径为【14.export\microbit-
```

### 第2页

```
3. 主要代码讲解
```

### 第3页

```
由代码可得，简单配置下串口并调用相关串口、K230的积木块进行数据获取。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
```

### 第4页

```
2. 找到本教程的hex程序，右击hex程序，将本教程的hex程序上传到microbit上
```


## 18.多主控通讯（另购）\Microbit-K230\12.microbit_k230手势识别\microbit_k230手势识别.pdf

**页数:** 5

### 第1页

```
microbit_k230手势识别
microbit_k230手势识别
k230和microbit通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和microbit通信
1. 实验前提
本教程使用的是microbit，对应例程路径为【14.export\microbit-K230\12.Microbit_k230_gesture】。
```

### 第2页

```
3. 主要代码讲解
由代码可得，简单配置下串口并调用相关串口、K230的积木块进行数据获取。
```

### 第3页

```
gesture：msg是手势信息，向上‘UP’,向下‘DOWN’，向左‘LEFT’，向右‘RIGHT’，中间‘MIDDLE’
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
2. 找到本教程的hex程序，右击hex程序，将本教程的hex程序上传到microbit上
```

### 第4页

```
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到手掌，并且手掌做出对应手势时，串口助手就会打印出k230传输给
microbit的信息。
gesture：是手势信息，向上‘UP’,向下‘DOWN’，向左‘LEFT’，向右‘RIGHT’，中间‘MIDDLE’
```


## 18.多主控通讯（另购）\Microbit-K230\13.microbit_k230OCR字符识别\microbit_k230OCR字符识别.pdf

**页数:** 5

### 第1页

```
microbit_k230OCR字符识别
microbit_k230OCR字符识别
k230和microbit通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和microbit通信
1. 实验前提
本教程使用的是microbit，对应例程路径为【14.export\microbit-K230\13.Microbit_k230_ocr_rec】。
```

### 第2页

```
3. 主要代码讲解
由代码可得，简单配置下串口并调用相关串口、K230的积木块进行数据获取。
```

### 第3页

```
msg：是ocr字符信息。
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
2. 找到本教程的hex程序，右击hex程序，将本教程的hex程序上传到microbit上
```

### 第4页

```
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到字符，串口助手就会打印出k230传输给microbit的信息。
msg：是ocr字符信息。
```


## 18.多主控通讯（另购）\Microbit-K230\14.microbit_k230物体检测\microbit_k230物体检测.pdf

**页数:** 5

### 第1页

```
microbit_k230物体检测
microbit_k230物体检测
k230和microbit通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和microbit通信
1. 实验前提
本教程使用的是microbit，对应例程路径为【14.export\microbit-
```

### 第2页

```
3. 主要代码讲解
由代码可得，简单配置下串口并调用相关串口、K230的积木块进行数据获取。
x：是识别出来框左上角的横坐标
```

### 第3页

```
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
msg：是物体的类型
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
2. 找到本教程的hex程序，右击hex程序，将本教程的hex程序上传到microbit上
```

### 第4页

```
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到物体时，串口助手就会打印出k230传输给microbit的信息。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
```


## 18.多主控通讯（另购）\Microbit-K230\15.microbit_k230目标跟踪\microbit_k230目标跟踪.pdf

**页数:** 7

### 第1页

```
microbit_k230目标跟踪
microbit_k230目标跟踪
k230和microbit通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和microbit通信
1. 实验前提
本教程使用的是microbit，对应例程路径为【14.export\microbit-
```

### 第2页

```
3. 主要代码讲解
```

### 第3页

```
以上函数为解析K230数据的函数，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
```

### 第4页

```
K230在开机时，画面中会出现一个绿色方框，请将绿框对准要跟踪的目标，（这里以超声波为例），等
待几秒，当绿框变为红框时，说明已检测到目标，此时移动目标物体，可以看到红框也会跟着动。
```


## 18.多主控通讯（另购）\Microbit-K230\16.microbit_k230自学习物体识别\microbit_k230自学习物体识别.pdf

**页数:** 5

### 第1页

```
microbit_k230自学习物体识别
microbit_k230自学习物体识别
k230和microbit通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和microbit通信
1. 实验前提
本教程使用的是microbit，对应例程路径为【14.export\microbit-
```

### 第2页

```
3. 主要代码讲解
由代码可得，简单配置下串口并调用相关串口、K230的积木块进行数据获取。
category：是识别出来的名称
score：是分数
```

### 第3页

```
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
K230在开机时，画面中会出现一个紫色方框，请将紫框对准要学习的物体，总共有两个物体，根据屏幕
提示操作学习两个物体。
两个物体都学习完毕后，紫框中如果出现对应的物体，则会显示物体名称和分数。
2. 找到本教程的hex程序，右击hex程序，将本教程的hex程序上传到microbit上
```

### 第4页

```
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到物体时，串口助手就会打印出k230传输给microbit的信息。
category：是识别出来的名称
score：是分数
```


## 18.多主控通讯（另购）\Microbit-K230\17.microbit_k230车牌识别\microbit_k230车牌识别.pdf

**页数:** 5

### 第1页

```
microbit_k230车牌识别
microbit_k230车牌识别
k230和microbit通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和microbit通信
1. 实验前提
本教程使用的是microbit，对应例程路径为【14.export\microbit-
```

### 第2页

```
3. 主要代码讲解
由代码可得，简单配置下串口并调用相关串口、K230的积木块进行数据获取。
```

### 第3页

```
licence_rec：msg是车牌字符信息。
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
2. 找到本教程的hex程序，右击hex程序，将本教程的hex程序上传到microbit上
```

### 第4页

```
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到字符，串口助手就会打印出k230传输给microbit的信息。
licence_rec：msg是车牌字符信息。
```


## 18.多主控通讯（另购）\Microbit-K230\2.microbit_k230条形码识别\microbit_k230条形码识别.pdf

**页数:** 5

### 第1页

```
microbit_k230条形码识别
microbit_k230条形码识别
k230和microbit通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和microbit通信
1. 实验前提
本教程使用的是microbit 对应例程路径为【14.export\microbit-K230\2.Microbit_k230_barcode】。
```

### 第2页

```
3. 主要代码讲解
由代码可得，简单配置下串口并调用相关串口、K230的积木块进行数据获取。
x：是识别出来框左上角的横坐标
```

### 第3页

```
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
msg：是条形码的内容
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
2. 找到本教程的hex程序，右击hex程序，将本教程的hex程序上传到microbit上
```

### 第4页

```
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到条形码时，串口助手就会打印出k230传输给arduino的信息。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
```


## 18.多主控通讯（另购）\Microbit-K230\3.microbit_k230二维码识别\microbit_k230二维码识别.pdf

**页数:** 5

### 第1页

```
microbit_k230二维码识别
microbit_k230二维码识别
k230和microbit通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和microbit通信
1. 实验前提
本教程使用的是microbit，对应例程路径为【14.export\microbit-K230\3.Microbit_k230_qrcode】。
```

### 第2页

```
3. 主要代码讲解
由代码可得，简单配置下串口并调用相关串口、K230的积木块进行数据获取。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
```

### 第3页

```
w：是识别出来框的宽度
h：是识别出来框的长度
msg：是二维码的内容
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
2. 找到本教程的hex程序，右击hex程序，将本教程的hex程序上传到microbit上
```

### 第4页

```
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到二维码时，串口助手就会打印出k230传输给microbit的信息。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
```


## 18.多主控通讯（另购）\Microbit-K230\4.microbit_k230Apriltag码识别\microbit_k230Apriltag码识别.pdf

**页数:** 6

### 第1页

```
micorbit_k230Apriltag码识别
micorbit_k230Apriltag码识别
k230和microbit通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和microbit通信
1. 实验前提
本教程使用的是microbit，对应例程路径为【14.export\microbit-K230\4.Microbit_k230_apriltag】。
```

### 第2页

```
3. 主要代码讲解
```

### 第3页

```
由代码可得，简单配置下串口并调用相关串口、K230的积木块进行数据获取。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
id：是apriltag的标签编号
degrees：是 apriltag的旋转角度
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
```

### 第4页

```
2. 找到本教程的hex程序，右击hex程序，将本教程的hex程序上传到microbit上
```


## 18.多主控通讯（另购）\Microbit-K230\5.microbit_k230DM码识别\microbit_k230DM码识别.pdf

**页数:** 5

### 第1页

```
microbit_k230DM码识别
microbit_k230DM码识别
k230和microbit通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和microbit通信
1. 实验前提
本教程使用的是microbit，对应例程路径为【14.export\microbit-K230\5.Microbit_k230_dmcode】。
```

### 第2页

```
3. 主要代码讲解
由代码可得，简单配置下串口并调用相关串口、K230的积木块进行数据获取。
```

### 第3页

```
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
msg：是dm码的内容
degrees：是dm码的旋转角度
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
```

### 第4页

```
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到DM码时，串口助手就会打印出k230传输给arduino的信息。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
```


## 18.多主控通讯（另购）\Microbit-K230\6.microbit_k230人脸检测\microbit_k230人脸检测.pdf

**页数:** 5

### 第1页

```
microbit_k230人脸检测
microbit_k230人脸检测
k230和microbit通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和microbit通信
1. 实验前提
本教程使用的是microbit，对应例程路径为【14.export\microbit-
```

### 第2页

```
3. 主要代码讲解
```

### 第3页

```
由代码可得，简单配置下串口并调用相关串口、K230的积木块进行数据获取。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
```

### 第4页

```
2. 找到本教程的hex程序，右击hex程序，将本教程的hex程序上传到microbit上
```


## 18.多主控通讯（另购）\Microbit-K230\7.microbit_k230注视方向\microbit_k230注视方向.pdf

**页数:** 5

### 第1页

```
microbit_k230注视方向
microbit_k230注视方向
k230和microbit通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和microbit通信
1. 实验前提
本教程使用的是microbit，对应例程路径为【14.export\microbit-
```

### 第2页

```
3. 主要代码讲解
```

### 第3页

```
由代码可得，简单配置下串口并调用相关串口、K230的积木块进行数据获取。
x0：是眼睛起始的横坐标
y0：是眼睛起始的纵坐标
x1：是注视方向的横坐标
y1：是注视方向的纵坐标
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
```

### 第4页

```
2. 找到本教程的hex程序，右击hex程序，将本教程的hex程序上传到microbit上
```


## 18.多主控通讯（另购）\Microbit-K230\8.microbit_k230人脸识别\microbit_k230人脸识别.pdf

**页数:** 5

### 第1页

```
microbit_k230人脸识别
microbit_k230人脸识别
k230和microbit通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和microbit通信
1. 实验前提
本教程使用的是microbit，对应例程路径为【14.export\microbit-
```

### 第2页

```
3. 主要代码讲解
以上函数为解析K230数据的函数，只有符合特定协议才可以解析出对应的数据。
```

### 第3页

```
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
name：是识别人的名称，如果是未注册则为‘unknown’
score：是识别人的分数
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
```

### 第4页

```
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到人脸时，串口助手就会打印出k230传输给stm32的信息。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
```


## 18.多主控通讯（另购）\Microbit-K230\9.microbit_k230人体检测\microbit_k230人体检测.pdf

**页数:** 6

### 第1页

```
microbit_k230人体检测
microbit_k230人体检测
k230和microbit通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和microbit通信
1. 实验前提
本教程使用的是microbit，对应例程路径为【14.export\microbit-
```

### 第2页

```
3. 主要代码讲解
```

### 第3页

```
由代码可得，简单配置下串口并调用相关串口、K230的积木块进行数据获取。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
```

### 第4页

```
2. 找到本教程的hex程序，右击hex程序，将本教程的hex程序上传到microbit上
```


## 18.多主控通讯（另购）\MSPM0-K230\1.k230颜色识别\k230颜色识别.pdf

**页数:** 5

### 第1页

```
k230颜色识别
k230颜色识别
k230和MSPM0通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和MSPM0通信
1. 实验前提
本教程使用的是MSPMG3507开发板，对应例程路径为【14.export\MSPM0-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
sprintf(print_buf, "pto error:pto_head=0x%02x , pto_tail=0x%02x\n",
pto_head, pto_tail);
uart0_send_string(print_buf);
return;
uint8_t data_index = 1;
```

### 第3页

```
sprintf(print_buf, "pto_len error:%d , data_len:%d\n", pto_len, num);
uart0_send_string(print_buf);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
sprintf(print_buf, "pto_id error:%d, func_id:%d\n", pto_id,
PTO_FUNC_ID);
uart0_send_string(print_buf);
return;
int x = values[2];
```

### 第4页

```
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到红色时，串口助手就会打印出k230传输给MSPM0的信息。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
```


## 18.多主控通讯（另购）\MSPM0-K230\10.k230跌倒检测\k230跌倒检测.pdf

**页数:** 5

### 第1页

```
k230跌倒检测
k230跌倒检测
k230和MSPM0通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和MSPM0通信
1. 实验前提
本教程使用的是MSPMG3507开发板，对应例程路径为【14.export\MSPM0-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
sprintf(print_buf, "pto error:pto_head=0x%02x , pto_tail=0x%02x\n",
pto_head, pto_tail);
uart0_send_string(print_buf);
return;
uint8_t data_index = 1;
```

### 第3页

```
values[i] = Pto_Char_To_Int((char*)data_buf+field_index[i]+1);
uint8_t pto_len = values[0];
if (pto_len != num)
sprintf(print_buf, "pto_len error:%d , data_len:%d\n", pto_len, num);
uart0_send_string(print_buf);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
sprintf(print_buf, "pto_id error:%d, func_id:%d\n", pto_id,
PTO_FUNC_ID);
```

### 第4页

```
2. MSPM0烧录例程生成的hex文件。
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到人体时，串口助手就会打印出k230传输给MSPM0的信息。
```


## 18.多主控通讯（另购）\MSPM0-K230\11.k230手掌检测\k230手掌检测.pdf

**页数:** 5

### 第1页

```
k230手掌检测
k230手掌检测
k230和MSPM0通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和MSPM0通信
1. 实验前提
本教程使用的是MSPMG3507开发板，对应例程路径为【14.export\MSPM0-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
sprintf(print_buf, "pto error:pto_head=0x%02x , pto_tail=0x%02x\n",
pto_head, pto_tail);
uart0_send_string(print_buf);
return;
uint8_t data_index = 1;
```

### 第3页

```
sprintf(print_buf, "pto_len error:%d , data_len:%d\n", pto_len, num);
uart0_send_string(print_buf);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
sprintf(print_buf, "pto_id error:%d, func_id:%d\n", pto_id,
PTO_FUNC_ID);
uart0_send_string(print_buf);
return;
int x = values[2];
```

### 第4页

```
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到手掌时，串口助手就会打印出k230传输给MSPM0的信息。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
```


## 18.多主控通讯（另购）\MSPM0-K230\12.k230手势识别\k230手势识别.pdf

**页数:** 5

### 第1页

```
k230手势识别
k230手势识别
k230和MSPM0通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和MSPM0通信
1. 实验前提
本教程使用的是MSPMG3507开发板，对应例程路径为【14.export\MSPM0-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
sprintf(print_buf, "pto error:pto_head=0x%02x , pto_tail=0x%02x\n",
pto_head, pto_tail);
uart0_send_string(print_buf);
return;
uint8_t data_index = 1;
```

### 第3页

```
values[i] = Pto_Char_To_Int((char*)data_buf+field_index[i]+1);
uint8_t pto_len = values[0];
if (pto_len != num)
sprintf(print_buf, "pto_len error:%d , data_len:%d\n", pto_len, num);
uart0_send_string(print_buf);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
sprintf(print_buf, "pto_id error:%d, func_id:%d\n", pto_id,
PTO_FUNC_ID);
```

### 第4页

```
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到手掌，并且手掌做出对应手势时，串口助手就会打印出k230传输给
MSPM0的信息。
gesture：是手势信息，向上‘UP’,向下‘DOWN’，向左‘LEFT’，向右‘RIGHT’，中间‘MIDDLE’
```


## 18.多主控通讯（另购）\MSPM0-K230\13.k230OCR字符识别\k230OCR字符识别.pdf

**页数:** 5

### 第1页

```
k230OCR字符识别
k230OCR字符识别
k230和MSPM0通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和MSPM0通信
1. 实验前提
本教程使用的是MSPMG3507开发板，对应例程路径为【14.export\MSPM0-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
sprintf(print_buf, "pto error:pto_head=0x%02x , pto_tail=0x%02x\n",
pto_head, pto_tail);
uart0_send_string(print_buf);
return;
uint8_t data_index = 1;
```

### 第3页

```
values[i] = Pto_Char_To_Int((char*)data_buf+field_index[i]+1);
uint8_t pto_len = values[0];
if (pto_len != num)
sprintf(print_buf, "pto_len error:%d , data_len:%d\n", pto_len, num);
uart0_send_string(print_buf);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
sprintf(print_buf, "pto_id error:%d, func_id:%d\n", pto_id,
PTO_FUNC_ID);
```

### 第4页

```
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到字符，串口助手就会打印出k230传输给MSPM0的信息。
msg：是ocr字符信息。
```


## 18.多主控通讯（另购）\MSPM0-K230\14.k230物体检测\k230物体检测.pdf

**页数:** 5

### 第1页

```
k230物体检测
k230物体检测
k230和MSPM0通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和MSPM0通信
1. 实验前提
本教程使用的是MSPMG3507开发板，对应例程路径为【14.export\MSPM0-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
sprintf(print_buf, "pto error:pto_head=0x%02x , pto_tail=0x%02x\n",
pto_head, pto_tail);
uart0_send_string(print_buf);
return;
uint8_t data_index = 1;
```

### 第3页

```
values[i] = Pto_Char_To_Int((char*)data_buf+field_index[i]+1);
uint8_t pto_len = values[0];
if (pto_len != num)
sprintf(print_buf, "pto_len error:%d , data_len:%d\n", pto_len, num);
uart0_send_string(print_buf);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
sprintf(print_buf, "pto_id error:%d, func_id:%d\n", pto_id,
PTO_FUNC_ID);
```

### 第4页

```
2. MSPM0烧录例程生成的hex文件。
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到物体时，串口助手就会打印出k230传输给MSPM0的信息。
```


## 18.多主控通讯（另购）\MSPM0-K230\15.k230目标跟踪\k230目标跟踪.pdf

**页数:** 6

### 第1页

```
k230目标跟踪
k230目标跟踪
k230和MSPM0通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和MSPM0通信
1. 实验前提
本教程使用的是MSPMG3507开发板，对应例程路径为【14.export\MSPM0-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
sprintf(print_buf, "pto error:pto_head=0x%02x , pto_tail=0x%02x\n",
pto_head, pto_tail);
uart0_send_string(print_buf);
return;
uint8_t data_index = 1;
```

### 第3页

```
sprintf(print_buf, "pto_len error:%d , data_len:%d\n", pto_len, num);
uart0_send_string(print_buf);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
sprintf(print_buf, "pto_id error:%d, func_id:%d\n", pto_id,
PTO_FUNC_ID);
uart0_send_string(print_buf);
return;
int x = values[2];
```

### 第4页

```
注意：请不要快速的移动待追踪的物体，否则会无法正确追踪
2. MSPM0烧录例程生成的hex文件。
```


## 18.多主控通讯（另购）\MSPM0-K230\16.k230自学习物体识别\k230自学习物体识别.pdf

**页数:** 5

### 第1页

```
k230自学习物体识别
k230自学习物体识别
k230和MSPM0通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和MSPM0通信
1. 实验前提
本教程使用的是MSPMG3507开发板，对应例程路径为【14.export\MSPM0-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
sprintf(print_buf, "pto error:pto_head=0x%02x , pto_tail=0x%02x\n",
pto_head, pto_tail);
uart0_send_string(print_buf);
return;
uint8_t data_index = 1;
```

### 第3页

```
values[i] = Pto_Char_To_Int((char*)data_buf+field_index[i]+1);
uint8_t pto_len = values[0];
if (pto_len != num)
sprintf(print_buf, "pto_len error:%d , data_len:%d\n", pto_len, num);
uart0_send_string(print_buf);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
sprintf(print_buf, "pto_id error:%d, func_id:%d\n", pto_id,
PTO_FUNC_ID);
```

### 第4页

```
两个物体都学习完毕后，紫框中如果出现对应的物体，则会显示物体名称和分数。
2. MSPM0烧录例程生成的hex文件。
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到物体时，串口助手就会打印出k230传输给MSPM0的信息。
category：是识别出来的名称
score：是分数
```


## 18.多主控通讯（另购）\MSPM0-K230\17.k230车牌识别\k230车牌识别.pdf

**页数:** 5

### 第1页

```
k230车牌识别
k230车牌识别
k230和MSPM0通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和MSPM0通信
1. 实验前提
本教程使用的是MSPMG3507开发板，对应例程路径为【14.export\MSPM0-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
sprintf(print_buf, "pto error:pto_head=0x%02x , pto_tail=0x%02x\n",
pto_head, pto_tail);
uart0_send_string(print_buf);
return;
uint8_t data_index = 1;
```

### 第3页

```
values[i] = Pto_Char_To_Int((char*)data_buf+field_index[i]+1);
uint8_t pto_len = values[0];
if (pto_len != num)
sprintf(print_buf, "pto_len error:%d , data_len:%d\n", pto_len, num);
uart0_send_string(print_buf);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
sprintf(print_buf, "pto_id error:%d, func_id:%d\n", pto_id,
PTO_FUNC_ID);
```

### 第4页

```
2. MSPM0烧录例程生成的hex文件。
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到字符，串口助手就会打印出k230传输给MSPM0的信息。
licence_rec：msg是车牌字符信息。
```


## 18.多主控通讯（另购）\MSPM0-K230\2.k230条形码识别\k230条形码识别.pdf

**页数:** 5

### 第1页

```
k230条形码识别
k230条形码识别
k230和MSPM0通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和MSPM0通信
1. 实验前提
本教程使用的是MSPMG3507开发板，对应例程路径为【14.export\MSPM0-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
sprintf(print_buf, "pto error:pto_head=0x%02x , pto_tail=0x%02x\n",
pto_head, pto_tail);
uart0_send_string(print_buf);
return;
uint8_t data_index = 1;
```

### 第3页

```
values[i] = Pto_Char_To_Int((char*)data_buf+field_index[i]+1);
uint8_t pto_len = values[0];
if (pto_len != num)
sprintf(print_buf, "pto_len error:%d , data_len:%d\n", pto_len, num);
uart0_send_string(print_buf);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
sprintf(print_buf, "pto_id error:%d, func_id:%d\n", pto_id,
PTO_FUNC_ID);
```

### 第4页

```
2. MSPM0烧录例程生成的hex文件。
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到条形码时，串口助手就会打印出k230传输给MSPM0的信息。
```


## 18.多主控通讯（另购）\MSPM0-K230\3.k230二维码识别\k230二维码识别.pdf

**页数:** 5

### 第1页

```
k230二维码识别
k230二维码识别
k230和MSPM0通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和MSPM0通信
1. 实验前提
本教程使用的是MSPMG3507开发板，对应例程路径为【14.export\MSPM0-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
sprintf(print_buf, "pto error:pto_head=0x%02x , pto_tail=0x%02x\n",
pto_head, pto_tail);
uart0_send_string(print_buf);
return;
uint8_t data_index = 1;
```

### 第3页

```
values[i] = Pto_Char_To_Int((char*)data_buf+field_index[i]+1);
uint8_t pto_len = values[0];
if (pto_len != num)
sprintf(print_buf, "pto_len error:%d , data_len:%d\n", pto_len, num);
uart0_send_string(print_buf);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
sprintf(print_buf, "pto_id error:%d, func_id:%d\n", pto_id,
PTO_FUNC_ID);
```

### 第4页

```
2. MSPM0烧录例程生成的hex文件。
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到二维码时，串口助手就会打印出k230传输给MSPM0的信息。
```


## 18.多主控通讯（另购）\MSPM0-K230\4.k230Apriltag码识别\k230Apriltag码识别.pdf

**页数:** 5

### 第1页

```
k230Apriltag码识别
k230Apriltag码识别
k230和MSPM0通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和MSPM0通信
1. 实验前提
本教程使用的是MSPMG3507开发板，对应例程路径为【14.export\MSPM0-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
sprintf(print_buf, "pto error:pto_head=0x%02x , pto_tail=0x%02x\n",
pto_head, pto_tail);
uart0_send_string(print_buf);
return;
uint8_t data_index = 1;
```

### 第3页

```
sprintf(print_buf, "pto_len error:%d , data_len:%d\n", pto_len, num);
uart0_send_string(print_buf);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
sprintf(print_buf, "pto_id error:%d, func_id:%d\n", pto_id,
PTO_FUNC_ID);
uart0_send_string(print_buf);
return;
int x = values[2];
```

### 第4页

```
2. MSPM0烧录例程生成的hex文件。
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到apriltag码时，串口助手就会打印出k230传输给MSPM0的信息。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
id：是apriltag的标签编号
degrees：是 apriltag的旋转角度
```


## 18.多主控通讯（另购）\MSPM0-K230\5.k230DM码识别\k230DM码识别.pdf

**页数:** 5

### 第1页

```
k230DM码识别
k230DM码识别
k230和MSPM0通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和MSPM0通信
1. 实验前提
本教程使用的是MSPMG3507开发板，对应例程路径为【14.export\MSPM0-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
sprintf(print_buf, "pto error:pto_head=0x%02x , pto_tail=0x%02x\n",
pto_head, pto_tail);
uart0_send_string(print_buf);
return;
uint8_t data_index = 1;
```

### 第3页

```
values[i] = Pto_Char_To_Int((char*)data_buf+field_index[i]+1);
uint8_t pto_len = values[0];
if (pto_len != num)
sprintf(print_buf, "pto_len error:%d , data_len:%d\n", pto_len, num);
uart0_send_string(print_buf);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
sprintf(print_buf, "pto_id error:%d, func_id:%d\n", pto_id,
PTO_FUNC_ID);
```

### 第4页

```
2. MSPM0烧录例程生成的hex文件。
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到DM码时，串口助手就会打印出k230传输给MSPM0的信息。
```


## 18.多主控通讯（另购）\MSPM0-K230\6.k230人脸检测\k230人脸检测.pdf

**页数:** 5

### 第1页

```
k230人脸检测
k230人脸检测
k230和MSPM0通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和MSPM0通信
1. 实验前提
本教程使用的是MSPMG3507开发板，对应例程路径为【14.export\MSPM0-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
sprintf(print_buf, "pto error:pto_head=0x%02x , pto_tail=0x%02x\n",
pto_head, pto_tail);
uart0_send_string(print_buf);
return;
uint8_t data_index = 1;
```

### 第3页

```
sprintf(print_buf, "pto_len error:%d , data_len:%d\n", pto_len, num);
uart0_send_string(print_buf);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
sprintf(print_buf, "pto_id error:%d, func_id:%d\n", pto_id,
PTO_FUNC_ID);
uart0_send_string(print_buf);
return;
int x = values[2];
```

### 第4页

```
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到人脸时，串口助手就会打印出k230传输给MSPM0的信息。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
```


## 18.多主控通讯（另购）\MSPM0-K230\7.k230注视方向\k230注视方向.pdf

**页数:** 5

### 第1页

```
k230注视方向
k230注视方向
k230和MSPM0通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和MSPM0通信
1. 实验前提
本教程使用的是MSPMG3507开发板，对应例程路径为【14.export\MSPM0-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
sprintf(print_buf, "pto error:pto_head=0x%02x , pto_tail=0x%02x\n",
pto_head, pto_tail);
uart0_send_string(print_buf);
return;
uint8_t data_index = 1;
```

### 第3页

```
sprintf(print_buf, "pto_len error:%d , data_len:%d\n", pto_len, num);
uart0_send_string(print_buf);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
sprintf(print_buf, "pto_id error:%d, func_id:%d\n", pto_id,
PTO_FUNC_ID);
uart0_send_string(print_buf);
return;
int x0 = values[2];
```

### 第4页

```
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到人脸时，串口助手就会打印出k230传输给MSPM0的信息。
x0：是眼睛起始的横坐标
y0：是眼睛起始的纵坐标
x1：是注视方向的横坐标
y1：是注视方向的纵坐标
```


## 18.多主控通讯（另购）\MSPM0-K230\8.k230人脸识别\k230人脸识别.pdf

**页数:** 5

### 第1页

```
k230人脸识别
k230人脸识别
k230和MSPM0通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和MSPM0通信
1. 实验前提
本教程使用的是MSPMG3507开发板，对应例程路径为【14.export\MSPM0-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
sprintf(print_buf, "pto error:pto_head=0x%02x , pto_tail=0x%02x\n",
pto_head, pto_tail);
uart0_send_string(print_buf);
return;
uint8_t data_index = 1;
```

### 第3页

```
values[i] = Pto_Char_To_Int((char*)data_buf+field_index[i]+1);
uint8_t pto_len = values[0];
if (pto_len != num)
sprintf(print_buf, "pto_len error:%d , data_len:%d\n", pto_len, num);
uart0_send_string(print_buf);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
sprintf(print_buf, "pto_id error:%d, func_id:%d\n", pto_id,
PTO_FUNC_ID);
```

### 第4页

```
2. MSPM0烧录例程生成的hex文件。
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到人脸时，串口助手就会打印出k230传输给MSPM0的信息。
```


## 18.多主控通讯（另购）\MSPM0-K230\9.k230人体检测\k230人体检测.pdf

**页数:** 5

### 第1页

```
k230人体检测
k230人体检测
k230和MSPM0通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和MSPM0通信
1. 实验前提
本教程使用的是MSPMG3507开发板，对应例程路径为【14.export\MSPM0-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
sprintf(print_buf, "pto error:pto_head=0x%02x , pto_tail=0x%02x\n",
pto_head, pto_tail);
uart0_send_string(print_buf);
return;
uint8_t data_index = 1;
```

### 第3页

```
sprintf(print_buf, "pto_len error:%d , data_len:%d\n", pto_len, num);
uart0_send_string(print_buf);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
sprintf(print_buf, "pto_id error:%d, func_id:%d\n", pto_id,
PTO_FUNC_ID);
uart0_send_string(print_buf);
return;
int x = values[2];
```

### 第4页

```
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到人体时，串口助手就会打印出k230传输给MSPM0的信息。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
```


## 18.多主控通讯（另购）\Pico-K230\1.k230颜色识别\k230颜色识别.pdf

**页数:** 4

### 第1页

```
k230颜色识别
k230颜色识别
k230和PICO2通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和PICO2通信
1. 实验前提
本教程使用的是PICO2开发板，对应例程路径为【14.export\PICO-
```

### 第2页

```
3. 主要代码讲解
from machine import UART, Pin
FUNC_ID = 1
uart1 = UART(1, baudrate=115200, tx=Pin(8), rx=Pin(9), bits=8, parity=None,
stop=0)
print("hello yahboom")
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
```

### 第3页

```
last_data = bytearray()
x, y, w, h = parse_data(data.rstrip(b'\n'))
print("color:x:%d, y:%d, w:%d, h:%d" % (x, y, w, h))
last_data = last_data + cur_data
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
4. 实验现象
```

### 第4页

```

```


## 18.多主控通讯（另购）\Pico-K230\10.k230跌倒检测\k230跌倒检测.pdf

**页数:** 4

### 第1页

```
k230跌倒检测
k230跌倒检测
k230和PICO2通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和PICO2通信
1. 实验前提
本教程使用的是PICO2开发板，对应例程路径为【14.export\PICO-
```

### 第2页

```
3. 主要代码讲解
from machine import UART, Pin
FUNC_ID = 10
uart1 = UART(1, baudrate=115200, tx=Pin(8), rx=Pin(9), bits=8, parity=None,
stop=0)
print("hello yahboom")
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
```

### 第3页

```
# data = bytearray(last_data + cur_data.decode('utf-8'), 'utf-8')
data = last_data + cur_data
last_data = bytearray()
x, y, w, h, msg, score = parse_data(data.rstrip(b'\n'))
print("falldown:x:%d, y:%d, w:%d, h:%d, %s, %.2f" % (x, y, w, h,
msg, score))
last_data = last_data + cur_data
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
```

### 第4页

```

```


## 18.多主控通讯（另购）\Pico-K230\11.k230手掌检测\k230手掌检测.pdf

**页数:** 4

### 第1页

```
k230手掌检测
k230手掌检测
k230和PICO2通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和PICO2通信
1. 实验前提
本教程使用的是PICO2开发板，对应例程路径为【14.export\PICO-
```

### 第2页

```
3. 主要代码讲解
from machine import UART, Pin
FUNC_ID = 11
uart1 = UART(1, baudrate=115200, tx=Pin(8), rx=Pin(9), bits=8, parity=None,
stop=0)
print("hello yahboom")
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
```

### 第3页

```
last_data = bytearray()
x, y, w, h = parse_data(data.rstrip(b'\n'))
print("hand:x:%d, y:%d, w:%d, h:%d" % (x, y, w, h))
last_data = last_data + cur_data
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
4. 实验现象
```

### 第4页

```

```


## 18.多主控通讯（另购）\Pico-K230\12.k230手势识别\k230手势识别.pdf

**页数:** 4

### 第1页

```
k230手势识别
k230手势识别
k230和PICO2通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和PICO2通信
1. 实验前提
本教程使用的是PICO2开发板，对应例程路径为【14.export\PICO-K230\12_pico_k230_gesture.py】。
```

### 第2页

```
3. 主要代码讲解
from machine import UART, Pin
FUNC_ID = 12
uart1 = UART(1, baudrate=115200, tx=Pin(8), rx=Pin(9), bits=8, parity=None,
stop=0)
print("hello yahboom")
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
```

### 第3页

```
last_data = last_data + cur_data
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
gesture：msg是手势信息，向上‘UP’,向下‘DOWN’，向左‘LEFT’，向右‘RIGHT’，中间‘MIDDLE’
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
2. 打开Thonny编辑器，连接PICO2主板，将程序文件打开并运行。
注意：PICO2主板需要提前下载好microPython固件。
3. 当K230摄像头画面识别到手掌，并且手掌做出对应手势时，终端会解析并打印出k230传输的信
```


## 18.多主控通讯（另购）\Pico-K230\13.k230OCR字符识别\k230OCR字符识别.pdf

**页数:** 4

### 第1页

```
k230OCR字符识别
k230OCR字符识别
k230和PICO2通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和PICO2通信
1. 实验前提
本教程使用的是PICO2开发板，对应例程路径为【14.export\PICO-K230\13_pico_k230_ocr_rec.py】。
```

### 第2页

```
3. 主要代码讲解
from machine import UART, Pin
FUNC_ID = 13
uart1 = UART(1, baudrate=115200, tx=Pin(8), rx=Pin(9), bits=8, parity=None,
stop=0)
print("hello yahboom")
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
```

### 第3页

```
last_data = last_data + cur_data
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
msg：是ocr字符信息。
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
2. 打开Thonny编辑器，连接PICO2主板，将程序文件打开并运行。
注意：PICO2主板需要提前下载好microPython固件。
3. 当K230摄像头画面识别到字符，终端会解析并打印出k230传输的信息。
```


## 18.多主控通讯（另购）\Pico-K230\14.k230物体检测\k230物体检测.pdf

**页数:** 4

### 第1页

```
k230物体检测
k230物体检测
k230和PICO2通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和PICO2通信
1. 实验前提
本教程使用的是PICO2开发板，对应例程路径为【14.export\PICO-
```

### 第2页

```
3. 主要代码讲解
from machine import UART, Pin
FUNC_ID = 14
uart1 = UART(1, baudrate=115200, tx=Pin(8), rx=Pin(9), bits=8, parity=None,
stop=0)
print("hello yahboom")
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
```

### 第3页

```
x, y, w, h, msg = parse_data(data.rstrip(b'\n'))
print("object:x:%d, y:%d, w:%d, h:%d" % (x, y, w, h), "class:", msg)
last_data = last_data + cur_data
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
msg：是物体的类型
4. 实验现象
```

### 第4页

```

```


## 18.多主控通讯（另购）\Pico-K230\15.k230目标跟踪\k230目标跟踪.pdf

**页数:** 5

### 第1页

```
k230目标跟踪
k230目标跟踪
k230和PICO2通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和PICO2通信
1. 实验前提
本教程使用的是PICO2开发板，对应例程路径为【14.export\PICO-
```

### 第2页

```
3. 主要代码讲解
from machine import UART, Pin
FUNC_ID = 15
uart1 = UART(1, baudrate=115200, tx=Pin(8), rx=Pin(9), bits=8, parity=None,
stop=0)
print("hello yahboom")
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
```

### 第3页

```
last_data = bytearray()
x, y, w, h = parse_data(data.rstrip(b'\n'))
print("tracker:x:%d, y:%d, w:%d, h:%d" % (x, y, w, h))
last_data = last_data + cur_data
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
4. 实验现象
```

### 第4页

```
注意：请不要快速的移动待追踪的物体，否则会无法正确追踪
2. 打开Thonny编辑器，连接PICO2主板，将程序文件打开并运行。
注意：PICO2主板需要提前下载好microPython固件。
3. 当K230摄像头画面识别到目标物体时，终端会解析并打印出k230传输的信息。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
```


## 18.多主控通讯（另购）\Pico-K230\16.k230自学习物体识别\k230自学习物体识别.pdf

**页数:** 4

### 第1页

```
k230自学习物体识别
k230自学习物体识别
k230和PICO2通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和PICO2通信
1. 实验前提
本教程使用的是PICO2开发板，对应例程路径为【14.export\PICO-
```

### 第2页

```
3. 主要代码讲解
from machine import UART, Pin
FUNC_ID = 16
uart1 = UART(1, baudrate=115200, tx=Pin(8), rx=Pin(9), bits=8, parity=None,
stop=0)
print("hello yahboom")
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
```

### 第3页

```
category, score = parse_data(data.rstrip(b'\n'))
print("category:%s, score:%.2f" % (category, score))
last_data = last_data + cur_data
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
category：是识别出来的名称
score：是分数
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
```

### 第4页

```

```


## 18.多主控通讯（另购）\Pico-K230\17.k230车牌识别\k230车牌识别.pdf

**页数:** 4

### 第1页

```
k230车牌识别
k230车牌识别
k230和PICO2通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和PICO2通信
1. 实验前提
本教程使用的是PICO2开发板，对应例程路径为【14.export\PICO-
```

### 第2页

```
3. 主要代码讲解
from machine import UART, Pin
FUNC_ID = 17
uart1 = UART(1, baudrate=115200, tx=Pin(8), rx=Pin(9), bits=8, parity=None,
stop=0)
print("hello yahboom")
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
```

### 第3页

```
last_data = last_data + cur_data
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
licence_rec：msg是车牌字符信息。
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
2. 打开Thonny编辑器，连接PICO2主板，将程序文件打开并运行。
注意：PICO2主板需要提前下载好microPython固件。
3. 当K230摄像头画面识别到字符，终端会解析并打印出k230传输的信息。
```

### 第4页

```

```


## 18.多主控通讯（另购）\Pico-K230\2.k230条形码识别\k230条形码识别.pdf

**页数:** 4

### 第1页

```
k230条形码识别
k230条形码识别
k230和PICO2通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和PICO2通信
1. 实验前提
本教程使用的是PICO2开发板，对应例程路径为【14.export\PICO-
```

### 第2页

```
3. 主要代码讲解
from machine import UART, Pin
FUNC_ID = 2
uart1 = UART(1, baudrate=115200, tx=Pin(8), rx=Pin(9), bits=8, parity=None,
stop=0)
print("hello yahboom")
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
```

### 第3页

```
x, y, w, h, msg = parse_data(data.rstrip(b'\n'))
print("barcode:x:%d, y:%d, w:%d, h:%d" % (x, y, w, h), "payload:",
last_data = last_data + cur_data
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
msg：是条形码的内容
4. 实验现象
```

### 第4页

```

```


## 18.多主控通讯（另购）\Pico-K230\3.k230二维码识别\k230二维码识别.pdf

**页数:** 4

### 第1页

```
k230二维码识别
k230二维码识别
k230和PICO2通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和PICO2通信
1. 实验前提
本教程使用的是PICO2开发板，对应例程路径为【14.export\PICO-K230\03_pico_k230_qrcode.py】。
```

### 第2页

```
3. 主要代码讲解
from machine import UART, Pin
FUNC_ID = 3
uart1 = UART(1, baudrate=115200, tx=Pin(8), rx=Pin(9), bits=8, parity=None,
stop=0)
print("hello yahboom")
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
```

### 第3页

```
x, y, w, h, msg = parse_data(data.rstrip(b'\n'))
print("qrcode:x:%d, y:%d, w:%d, h:%d" % (x, y, w, h), "payload:",
last_data = last_data + cur_data
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
msg：是二维码的内容
4. 实验现象
```

### 第4页

```

```


## 18.多主控通讯（另购）\Pico-K230\4.k230Apriltag码识别\k230Apriltag码识别.pdf

**页数:** 4

### 第1页

```
k230Apriltag码识别
k230Apriltag码识别
k230和PICO2通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和PICO2通信
1. 实验前提
本教程使用的是PICO2开发板，对应例程路径为【14.export\PICO-K230\04_pico_k230_apriltag.py】。
```

### 第2页

```
3. 主要代码讲解
from machine import UART, Pin
FUNC_ID = 4
uart1 = UART(1, baudrate=115200, tx=Pin(8), rx=Pin(9), bits=8, parity=None,
stop=0)
print("hello yahboom")
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
```

### 第3页

```
last_data = bytearray()
x, y, w, h, id, degrees = parse_data(data.rstrip(b'\n'))
print("apriltag:x:%d, y:%d, w:%d, h:%d, id:%d, degrees:%d" % (x, y,
w, h, id, degrees))
last_data = last_data + cur_data
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
```

### 第4页

```

```


## 18.多主控通讯（另购）\Pico-K230\5.k230DM码识别\k230DM码识别.pdf

**页数:** 4

### 第1页

```
k230DM码识别
k230DM码识别
k230和PICO2通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和PICO2通信
1. 实验前提
本教程使用的是PICO2开发板，对应例程路径为【14.export\PICO-
```

### 第2页

```
3. 主要代码讲解
from machine import UART, Pin
FUNC_ID = 5
uart1 = UART(1, baudrate=115200, tx=Pin(8), rx=Pin(9), bits=8, parity=None,
stop=0)
print("hello yahboom")
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
```

### 第3页

```
data = last_data + cur_data
last_data = bytearray()
x, y, w, h, msg, degrees = parse_data(data.rstrip(b'\n'))
print("dmcode:x:%d, y:%d, w:%d, h:%d, msg:%s, degrees:%d" % (x, y,
w, h, msg, degrees))
last_data = last_data + cur_data
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
```

### 第4页

```

```


## 18.多主控通讯（另购）\Pico-K230\6.k230人脸检测\k230人脸检测.pdf

**页数:** 4

### 第1页

```
k230人脸检测
k230人脸检测
k230和PICO2通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和PICO2通信
1. 实验前提
本教程使用的是PICO2开发板，对应例程路径为【14.export\PICO-
```

### 第2页

```
3. 主要代码讲解
from machine import UART, Pin
FUNC_ID = 6
uart1 = UART(1, baudrate=115200, tx=Pin(8), rx=Pin(9), bits=8, parity=None,
stop=0)
print("hello yahboom")
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
```

### 第3页

```
last_data = bytearray()
x, y, w, h = parse_data(data.rstrip(b'\n'))
print("face:x:%d, y:%d, w:%d, h:%d" % (x, y, w, h))
last_data = last_data + cur_data
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
4. 实验现象
```

### 第4页

```

```


## 18.多主控通讯（另购）\Pico-K230\7.k230注视方向\k230注视方向.pdf

**页数:** 4

### 第1页

```
k230注视方向
k230注视方向
k230和PICO2通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和PICO2通信
1. 实验前提
本教程使用的是PICO2开发板，对应例程路径为【14.export\PICO-
```

### 第2页

```
3. 主要代码讲解
from machine import UART, Pin
FUNC_ID = 7
uart1 = UART(1, baudrate=115200, tx=Pin(8), rx=Pin(9), bits=8, parity=None,
stop=0)
print("hello yahboom")
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
```

### 第3页

```
x0, y0, x1, y1 = parse_data(data.rstrip(b'\n'))
print("eye:x0:%d, y0:%d, x1:%d, y1:%d" % (x0, y0, x1, y1))
last_data = last_data + cur_data
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x0：是眼睛起始的横坐标
y0：是眼睛起始的纵坐标
x1：是注视方向的横坐标
y1：是注视方向的纵坐标
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
```

### 第4页

```

```


## 18.多主控通讯（另购）\Pico-K230\8.k230人脸识别\k230人脸识别.pdf

**页数:** 4

### 第1页

```
k230人脸识别
k230人脸识别
k230和PICO2通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和PICO2通信
1. 实验前提
本教程使用的是PICO2开发板，对应例程路径为【14.export\PICO-
```

### 第2页

```
3. 主要代码讲解
from machine import UART, Pin
FUNC_ID = 8
uart1 = UART(1, baudrate=115200, tx=Pin(8), rx=Pin(9), bits=8, parity=None,
stop=0)
print("hello yahboom")
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
```

### 第3页

```
data = last_data + cur_data
last_data = bytearray()
x, y, w, h, msg, score = parse_data(data.rstrip(b'\n'))
print("face recogition:x:%d, y:%d, w:%d, h:%d, msg:%s, score:%d" %
(x, y, w, h, msg, score))
last_data = last_data + cur_data
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
```

### 第4页

```

```


## 18.多主控通讯（另购）\Pico-K230\9.k230人体检测\k230人体检测.pdf

**页数:** 4

### 第1页

```
k230人体检测
k230人体检测
k230和PICO2通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和PICO2通信
1. 实验前提
本教程使用的是PICO2开发板，对应例程路径为【14.export\PICO-
```

### 第2页

```
3. 主要代码讲解
from machine import UART, Pin
FUNC_ID = 9
uart1 = UART(1, baudrate=115200, tx=Pin(8), rx=Pin(9), bits=8, parity=None,
stop=0)
print("hello yahboom")
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
```

### 第3页

```
last_data = bytearray()
x, y, w, h = parse_data(data.rstrip(b'\n'))
print("person:x:%d, y:%d, w:%d, h:%d" % (x, y, w, h))
last_data = last_data + cur_data
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
4. 实验现象
```

### 第4页

```

```


## 18.多主控通讯（另购）\raspberrypi-K230\1.k230颜色识别\k230颜色识别.pdf

**页数:** 4

### 第1页

```
k230颜色识别
k230颜色识别
k230和树莓派通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和树莓派通信
1. 实验前提
本教程使用的是树莓派5开发板，对应例程路径为【14.export\Raspberrypi-
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 1
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
2. 将程序文件传入系统，并打开终端进入对应目录，再运行以下命令开启程序。
```

### 第4页

```

```


## 18.多主控通讯（另购）\raspberrypi-K230\10.k230跌倒检测\k230跌倒检测.pdf

**页数:** 4

### 第1页

```
k230跌倒检测
k230跌倒检测
k230和树莓派通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和树莓派通信
1. 实验前提
本教程使用的是树莓派5开发板，对应例程路径为【14.export\Raspberrypi-
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 10
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
data = ser.readline()
# print("rx:", data)
x, y, w, h, msg, score = parse_data(data.rstrip(b'\n'))
print("falldown:x:%d, y:%d, w:%d, h:%d, %s, %.2f" % (x, y, w, h, msg,
score))
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
```

### 第4页

```

```


## 18.多主控通讯（另购）\raspberrypi-K230\11.k230手掌检测\k230手掌检测.pdf

**页数:** 4

### 第1页

```
k230手掌检测
k230手掌检测
k230和树莓派通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和树莓派通信
1. 实验前提
本教程使用的是树莓派5开发板，对应例程路径为【14.export\Raspberrypi-
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 11
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
x, y, w, h = parse_data(data.rstrip(b'\n'))
print("hand:x:%d, y:%d, w:%d, h:%d" % (x, y, w, h))
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
```

### 第4页

```

```


## 18.多主控通讯（另购）\raspberrypi-K230\12.k230手势识别\k230手势识别.pdf

**页数:** 4

### 第1页

```
k230手势识别
k230手势识别
k230和树莓派通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和树莓派通信
1. 实验前提
本教程使用的是树莓派5开发板，对应例程路径为【14.export\Raspberrypi-
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 12
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
gesture：msg是手势信息，向上‘UP’,向下‘DOWN’，向左‘LEFT’，向右‘RIGHT’，中间‘MIDDLE’
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
2. 将程序文件传入系统，并打开终端进入对应目录，再运行以下命令开启程序。
python3 12_k230_gesture.py
3. 当K230摄像头画面识别到手掌，并且手掌做出对应手势时，终端会解析并打印出k230传输的信
gesture：是手势信息，向上‘UP’,向下‘DOWN’，向左‘LEFT’，向右‘RIGHT’，中间‘MIDDLE’
```


## 18.多主控通讯（另购）\raspberrypi-K230\13.k230OCR字符识别\k230OCR字符识别.pdf

**页数:** 4

### 第1页

```
k230OCR字符识别
k230OCR字符识别
k230和树莓派通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和树莓派通信
1. 实验前提
本教程使用的是树莓派5开发板，对应例程路径为【14.export\Raspberrypi-
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 13
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
msg：是ocr字符信息。
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
2. 将程序文件传入系统，并打开终端进入对应目录，再运行以下命令开启程序。
python3 13_k230_ocr_rec.py
3. 当K230摄像头画面识别到字符，终端会解析并打印出k230传输的信息。
msg：是ocr字符信息。
```


## 18.多主控通讯（另购）\raspberrypi-K230\14.k230物体检测\k230物体检测.pdf

**页数:** 4

### 第1页

```
k230物体检测
k230物体检测
k230和树莓派通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和树莓派通信
1. 实验前提
本教程使用的是树莓派5开发板，对应例程路径为【14.export\Raspberrypi-
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 14
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
print("object:x:%d, y:%d, w:%d, h:%d" % (x, y, w, h), "class:", msg)
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
msg：是物体的类型
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
```

### 第4页

```

```


## 18.多主控通讯（另购）\raspberrypi-K230\15.k230目标跟踪\k230目标跟踪.pdf

**页数:** 5

### 第1页

```
k230目标跟踪
k230目标跟踪
k230和树莓派通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和树莓派通信
1. 实验前提
本教程使用的是树莓派5开发板，对应例程路径为【14.export\Raspberrypi-
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 15
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
x, y, w, h = parse_data(data.rstrip(b'\n'))
print("tracker:x:%d, y:%d, w:%d, h:%d" % (x, y, w, h))
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
```

### 第4页

```
注意：请不要快速的移动待追踪的物体，否则会无法正确追踪
2. 将程序文件传入系统，并打开终端进入对应目录，再运行以下命令开启程序。
python3 15_k230_nano_tracker.py
3. 当K230摄像头画面识别到目标物体时，终端会解析并打印出k230传输的信息。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
```


## 18.多主控通讯（另购）\raspberrypi-K230\16.k230自学习物体识别\k230自学习物体识别.pdf

**页数:** 4

### 第1页

```
k230自学习物体识别
k230自学习物体识别
k230和树莓派通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和树莓派通信
1. 实验前提
本教程使用的是树莓派5开发板，对应例程路径为【14.export\Raspberrypi-
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 16
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
print("category:%s, score:%.2f" % (category, score))
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
category：是识别出来的名称
score：是分数
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
K230在开机时，画面中会出现一个紫色方框，请将紫框对准要学习的物体，总共有两个物体，根据屏幕
提示操作学习两个物体。
```

### 第4页

```

```


## 18.多主控通讯（另购）\raspberrypi-K230\17.k230车牌识别\k230车牌识别.pdf

**页数:** 4

### 第1页

```
k230车牌识别
k230车牌识别
k230和树莓派通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和树莓派通信
1. 实验前提
本教程使用的是树莓派5开发板，对应例程路径为【14.export\Raspberrypi-
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 17
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
licence_rec：msg是车牌字符信息。
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
2. 将程序文件传入系统，并打开终端进入对应目录，再运行以下命令开启程序。
python3 17_k230_licence_rec.py
3. 当K230摄像头画面识别到字符，终端会解析并打印出k230传输的信息。
licence_rec：msg是车牌字符信息。
```


## 18.多主控通讯（另购）\raspberrypi-K230\2.k230条形码识别\k230条形码识别.pdf

**页数:** 4

### 第1页

```
k230条形码识别
k230条形码识别
k230和树莓派通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和树莓派通信
1. 实验前提
本教程使用的是树莓派5开发板，对应例程路径为【14.export\Raspberrypi-
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 2
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
print("barcode:x:%d, y:%d, w:%d, h:%d" % (x, y, w, h), "payload:", msg)
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
msg：是条形码的内容
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
```

### 第4页

```

```


## 18.多主控通讯（另购）\raspberrypi-K230\3.k230二维码识别\k230二维码识别.pdf

**页数:** 4

### 第1页

```
k230二维码识别
k230二维码识别
k230和树莓派通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和树莓派通信
1. 实验前提
本教程使用的是树莓派5开发板，对应例程路径为【14.export\Raspberrypi-
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 3
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
print("qrcode:x:%d, y:%d, w:%d, h:%d" % (x, y, w, h), "payload:", msg)
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
msg：是二维码的内容
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
```

### 第4页

```

```


## 18.多主控通讯（另购）\raspberrypi-K230\4.k230Apriltag码识别\k230Apriltag码识别.pdf

**页数:** 4

### 第1页

```
k230Apriltag码识别
k230Apriltag码识别
k230和树莓派通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和树莓派通信
1. 实验前提
本教程使用的是树莓派5开发板，对应例程路径为【14.export\Raspberrypi-
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 4
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
x, y, w, h, id, degrees = parse_data(data.rstrip(b'\n'))
print("apriltag:x:%d, y:%d, w:%d, h:%d, id:%d, degrees:%d" % (x, y, w,
h, id, degrees))
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
id：是apriltag的标签编号
degrees：是 apriltag的旋转角度
```

### 第4页

```

```


## 18.多主控通讯（另购）\raspberrypi-K230\5.k230DM码识别\k230DM码识别.pdf

**页数:** 4

### 第1页

```
k230DM码识别
k230DM码识别
k230和树莓派通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和树莓派通信
1. 实验前提
本教程使用的是树莓派5开发板，对应例程路径为【14.export\Raspberrypi-
```

### 第2页

```
3. 主要代码讲解
import serial
import time
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 5
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
```

### 第3页

```
data = ser.readline()
# print("rx:", data)
x, y, w, h, msg, degrees = parse_data(data.rstrip(b'\n'))
print("dmcode:x:%d, y:%d, w:%d, h:%d, msg:%s, degrees:%d" % (x, y, w, h,
msg, degrees))
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
```

### 第4页

```

```


## 18.多主控通讯（另购）\raspberrypi-K230\6.k230人脸检测\k230人脸检测.pdf

**页数:** 4

### 第1页

```
k230人脸检测
k230人脸检测
k230和树莓派通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和树莓派通信
1. 实验前提
本教程使用的是树莓派5开发板，对应例程路径为【14.export\Raspberrypi-
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 6
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
x, y, w, h = parse_data(data.rstrip(b'\n'))
print("face:x:%d, y:%d, w:%d, h:%d" % (x, y, w, h))
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
```

### 第4页

```

```


## 18.多主控通讯（另购）\raspberrypi-K230\7.k230注视方向\k230注视方向.pdf

**页数:** 4

### 第1页

```
k230注视方向
k230注视方向
k230和树莓派通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和树莓派通信
1. 实验前提
本教程使用的是树莓派5开发板，对应例程路径为【14.export\Raspberrypi-
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 7
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
print("eye:x0:%d, y0:%d, x1:%d, y1:%d" % (x0, y0, x1, y1))
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x0：是眼睛起始的横坐标
y0：是眼睛起始的纵坐标
x1：是注视方向的横坐标
y1：是注视方向的纵坐标
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
```

### 第4页

```

```


## 18.多主控通讯（另购）\raspberrypi-K230\8.k230人脸识别\k230人脸识别.pdf

**页数:** 4

### 第1页

```
k230人脸识别
k230人脸识别
k230和树莓派通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和树莓派通信
1. 实验前提
本教程使用的是树莓派5开发板，对应例程路径为【14.export\Raspberrypi-
```

### 第2页

```
3. 主要代码讲解
import serial
import time
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 8
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
```

### 第3页

```
data = ser.readline()
# print("rx:", data)
x, y, w, h, msg, score = parse_data(data.rstrip(b'\n'))
print("face recogition:x:%d, y:%d, w:%d, h:%d, msg:%s, score:%d" % (x,
y, w, h, msg, score))
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
```

### 第4页

```

```


## 18.多主控通讯（另购）\raspberrypi-K230\9.k230人体检测\k230人体检测.pdf

**页数:** 4

### 第1页

```
k230人体检测
k230人体检测
k230和树莓派通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和树莓派通信
1. 实验前提
本教程使用的是树莓派5开发板，对应例程路径为【14.export\Raspberrypi-
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 9
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
x, y, w, h = parse_data(data.rstrip(b'\n'))
print("person:x:%d, y:%d, w:%d, h:%d" % (x, y, w, h))
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
```

### 第4页

```

```


## 18.多主控通讯（另购）\RDK-K230\1.k230颜色识别\k230颜色识别.pdf

**页数:** 4

### 第1页

```
k230颜色识别
k230颜色识别
k230和RDK X5通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和RDK X5通信
1. 实验前提
本教程使用的是RDK X5开发板，对应例程路径为【14.export\RDK-K230\01_k230_color_detect.py】。
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 1
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
2. 将程序文件传入系统，并打开终端进入对应目录，再运行以下命令开启程序。
```

### 第4页

```

```


## 18.多主控通讯（另购）\RDK-K230\10.k230跌倒检测\k230跌倒检测.pdf

**页数:** 4

### 第1页

```
k230跌倒检测
k230跌倒检测
k230和RDK X5通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和RDK X5通信
1. 实验前提
本教程使用的是RDK X5开发板，对应例程路径为【14.export\RDK-
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 10
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
# print("rx:", data)
x, y, w, h, msg, score = parse_data(data.rstrip(b'\n'))
print("falldown:x:%d, y:%d, w:%d, h:%d, %s, %.2f" % (x, y, w, h, msg,
score))
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
state：是识别的状态，检测到跌倒状态是“Fall”，检测到未跌倒状态是“NoFall”
```

### 第4页

```

```


## 18.多主控通讯（另购）\RDK-K230\11.k230手掌检测\k230手掌检测.pdf

**页数:** 4

### 第1页

```
k230手掌检测
k230手掌检测
k230和RDK X5通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和RDK X5通信
1. 实验前提
本教程使用的是RDK X5开发板，对应例程路径为【14.export\RDK-K230\11_k230_hand_detect.py】。
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 11
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
print("hand:x:%d, y:%d, w:%d, h:%d" % (x, y, w, h))
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
```


## 18.多主控通讯（另购）\RDK-K230\12.k230手势识别\k230手势识别.pdf

**页数:** 4

### 第1页

```
k230手势识别
k230手势识别
k230和RDK X5通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和RDK X5通信
1. 实验前提
本教程使用的是RDK X5开发板，对应例程路径为【14.export\RDK-K230\12_k230_gesture.py】。
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 12
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
gesture：msg是手势信息，向上‘UP’,向下‘DOWN’，向左‘LEFT’，向右‘RIGHT’，中间‘MIDDLE’
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
2. 将程序文件传入系统，并打开终端进入对应目录，再运行以下命令开启程序。
python3 12_k230_gesture.py
3. 当K230摄像头画面识别到手掌，并且手掌做出对应手势时，终端会解析并打印出k230传输的信
gesture：是手势信息，向上‘UP’,向下‘DOWN’，向左‘LEFT’，向右‘RIGHT’，中间‘MIDDLE’
```


## 18.多主控通讯（另购）\RDK-K230\13.k230OCR字符识别\k230OCR字符识别.pdf

**页数:** 4

### 第1页

```
k230OCR字符识别
k230OCR字符识别
k230和RDK X5通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和RDK X5通信
1. 实验前提
本教程使用的是RDK X5开发板，对应例程路径为【14.export\RDK-K230\13_k230_ocr_rec.py】。
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 13
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
msg：是ocr字符信息。
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
2. 将程序文件传入系统，并打开终端进入对应目录，再运行以下命令开启程序。
python3 13_k230_ocr_rec.py
3. 当K230摄像头画面识别到字符，终端会解析并打印出k230传输的信息。
msg：是ocr字符信息。
```


## 18.多主控通讯（另购）\RDK-K230\14.k230物体检测\k230物体检测.pdf

**页数:** 4

### 第1页

```
k230物体检测
k230物体检测
k230和RDK X5通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和RDK X5通信
1. 实验前提
本教程使用的是RDK X5开发板，对应例程路径为【14.export\RDK-
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 14
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
msg：是物体的类型
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
```

### 第4页

```

```


## 18.多主控通讯（另购）\RDK-K230\15.k230目标跟踪\k230目标跟踪.pdf

**页数:** 5

### 第1页

```
k230目标跟踪
k230目标跟踪
k230和RDK X5通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和RDK X5通信
1. 实验前提
本教程使用的是RDK X5开发板，对应例程路径为【14.export\RDK-
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 15
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
print("tracker:x:%d, y:%d, w:%d, h:%d" % (x, y, w, h))
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
```

### 第4页

```
注意：请不要快速的移动待追踪的物体，否则会无法正确追踪
2. 将程序文件传入系统，并打开终端进入对应目录，再运行以下命令开启程序。
python3 15_k230_nano_tracker.py
3. 当K230摄像头画面识别到目标物体时，终端会解析并打印出k230传输的信息。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
```


## 18.多主控通讯（另购）\RDK-K230\16.k230自学习物体识别\k230自学习物体识别.pdf

**页数:** 4

### 第1页

```
k230自学习物体识别
k230自学习物体识别
k230和RDK X5通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和RDK X5通信
1. 实验前提
本教程使用的是RDK X5开发板，对应例程路径为【14.export\RDK-
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 16
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
category：是识别出来的名称
score：是分数
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
K230在开机时，画面中会出现一个紫色方框，请将紫框对准要学习的物体，总共有两个物体，根据屏幕
提示操作学习两个物体。
两个物体都学习完毕后，紫框中如果出现对应的物体，则会显示物体名称和分数。
```

### 第4页

```

```


## 18.多主控通讯（另购）\RDK-K230\17.k230车牌识别\k230车牌识别.pdf

**页数:** 4

### 第1页

```
k230车牌识别
k230车牌识别
k230和RDK X5通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和RDK X5通信
1. 实验前提
本教程使用的是RDK X5开发板，对应例程路径为【14.export\RDK-K230\17_k230_licence_rec.py】。
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 17
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
licence_rec：msg是车牌字符信息。
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
2. 将程序文件传入系统，并打开终端进入对应目录，再运行以下命令开启程序。
python3 17_k230_licence_rec.py
3. 当K230摄像头画面识别到字符，终端会解析并打印出k230传输的信息。
licence_rec：msg是车牌字符信息。
```


## 18.多主控通讯（另购）\RDK-K230\2.k230条形码识别\k230条形码识别.pdf

**页数:** 4

### 第1页

```
k230条形码识别
k230条形码识别
k230和RDK X5通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和RDK X5通信
1. 实验前提
本教程使用的是RDK X5开发板，对应例程路径为【14.export\RDK-K230\02_k230_barcode.py】。
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 2
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
msg：是条形码的内容
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
```

### 第4页

```

```


## 18.多主控通讯（另购）\RDK-K230\3.k230二维码识别\k230二维码识别.pdf

**页数:** 4

### 第1页

```
k230二维码识别
k230二维码识别
k230和RDK X5通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和RDK X5通信
1. 实验前提
本教程使用的是RDK X5开发板，对应例程路径为【14.export\RDK-K230\03_k230_qrcode.py】。
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 3
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
msg：是二维码的内容
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
```

### 第4页

```

```


## 18.多主控通讯（另购）\RDK-K230\4.k230Apriltag码识别\k230Apriltag码识别.pdf

**页数:** 4

### 第1页

```
k230Apriltag码识别
k230Apriltag码识别
k230和RDK X5通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和RDK X5通信
1. 实验前提
本教程使用的是RDK X5开发板，对应例程路径为【14.export\RDK-K230\04_k230_apriltag.py】。
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 4
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
print("apriltag:x:%d, y:%d, w:%d, h:%d, id:%d, degrees:%d" % (x, y, w,
h, id, degrees))
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
id：是apriltag的标签编号
degrees：是 apriltag的旋转角度
4. 实验现象
```

### 第4页

```

```


## 18.多主控通讯（另购）\RDK-K230\5.k230DM码识别\k230DM码识别.pdf

**页数:** 4

### 第1页

```
k230DM码识别
k230DM码识别
k230和RDK X5通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和RDK X5通信
1. 实验前提
本教程使用的是RDK X5开发板，对应例程路径为【14.export\RDK-K230\05_k230_dmcode.py】。
```

### 第2页

```
3. 主要代码讲解
import serial
import time
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 5
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
```

### 第3页

```
# print("rx:", data)
x, y, w, h, msg, degrees = parse_data(data.rstrip(b'\n'))
print("dmcode:x:%d, y:%d, w:%d, h:%d, msg:%s, degrees:%d" % (x, y, w, h,
msg, degrees))
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
msg：是dm码的内容
```

### 第4页

```

```


## 18.多主控通讯（另购）\RDK-K230\6.k230人脸检测\k230人脸检测.pdf

**页数:** 4

### 第1页

```
k230人脸检测
k230人脸检测
k230和RDK X5通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和RDK X5通信
1. 实验前提
本教程使用的是RDK X5开发板，对应例程路径为【14.export\RDK-K230\06_k230_face_detect.py】。
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 6
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
print("face:x:%d, y:%d, w:%d, h:%d" % (x, y, w, h))
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
```

### 第4页

```

```


## 18.多主控通讯（另购）\RDK-K230\7.k230注视方向\k230注视方向.pdf

**页数:** 4

### 第1页

```
k230注视方向
k230注视方向
k230和RDK X5通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和RDK X5通信
1. 实验前提
本教程使用的是RDK X5开发板，对应例程路径为【14.export\RDK-K230\07_k230_eye_gaze.py】。
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 7
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x0：是眼睛起始的横坐标
y0：是眼睛起始的纵坐标
x1：是注视方向的横坐标
y1：是注视方向的纵坐标
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
2. 将程序文件传入系统，并打开终端进入对应目录，再运行以下命令开启程序。
```

### 第4页

```

```


## 18.多主控通讯（另购）\RDK-K230\8.k230人脸识别\k230人脸识别.pdf

**页数:** 4

### 第1页

```
k230人脸识别
k230人脸识别
k230和RDK X5通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和RDK X5通信
1. 实验前提
本教程使用的是RDK X5开发板，对应例程路径为【14.export\RDK-
```

### 第2页

```
3. 主要代码讲解
import serial
import time
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 8
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
```

### 第3页

```
# print("rx:", data)
x, y, w, h, msg, score = parse_data(data.rstrip(b'\n'))
print("face recogition:x:%d, y:%d, w:%d, h:%d, msg:%s, score:%d" % (x,
y, w, h, msg, score))
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
name：是识别人的名称，如果是未注册则为‘unknown’
```

### 第4页

```

```


## 18.多主控通讯（另购）\RDK-K230\9.k230人体检测\k230人体检测.pdf

**页数:** 4

### 第1页

```
k230人体检测
k230人体检测
k230和RDK X5通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和RDK X5通信
1. 实验前提
本教程使用的是RDK X5开发板，对应例程路径为【14.export\RDK-
```

### 第2页

```
3. 主要代码讲解
import serial
com="/dev/ttyUSB0"
ser = serial.Serial(com, 115200)
FUNC_ID = 9
def parse_data(data):
if data[0] == ord('$') and data[len(data)-1] == ord('#'):
data_list = data[1:len(data)-1].decode('utf-8').split(',')
data_len = int(data_list[0])
data_id = int(data_list[1])
```

### 第3页

```
print("person:x:%d, y:%d, w:%d, h:%d" % (x, y, w, h))
以上程序为解析K230数据的功能，只有符合特定协议才可以解析出对应的数据。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
4. 实验现象
1. 连接好线后，k230视觉模块脱机运行
K230连接Canmv IDE后，打开对应程序，点击工具栏的 【Save open script to CanMV board (as
main.py)】，然后重启K230。
```

### 第4页

```

```


## 18.多主控通讯（另购）\STM32-K230\1.stm32_k230颜色识别\stm32_k230颜色识别.pdf

**页数:** 5

### 第1页

```
stm32_k230颜色识别
stm32_k230颜色识别
k230和stm32通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和stm32通信
1. 实验前提
本教程使用的是STM32F103C8T6开发板，对应例程路径为【14.export\STM32-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
printf("pto error:pto_head=0x%02x , pto_tail=0x%02x\n", pto_head,
pto_tail);
return;
uint8_t data_index = 1;
uint8_t field_index[PTO_BUF_LEN_MAX] = {0};
```

### 第3页

```
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
printf("pto_id error:%d, func_id:%d\n", pto_id, PTO_FUNC_ID);
return;
int x = values[2];
int y = values[3];
int w = values[4];
int h = values[5];
printf("color:x:%d, y:%d, w:%d, h:%d\n", x, y, w, h);
以上函数为解析K230数据的函数，只有符合特定协议才可以解析出对应的数据。
```

### 第4页

```
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到红色时，串口助手就会打印出k230传输给stm32的信息。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
```


## 18.多主控通讯（另购）\STM32-K230\10.stm32_k230跌倒检测\stm32_k230跌倒检测.pdf

**页数:** 5

### 第1页

```
stm32_k230跌倒检测
stm32_k230跌倒检测
k230和stm32通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和stm32通信
1. 实验前提
本教程使用的是STM32F103C8T6开发板，对应例程路径为【14.export\STM32-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
printf("pto error:pto_head=0x%02x , pto_tail=0x%02x\n", pto_head,
pto_tail);
return;
uint8_t data_index = 1;
uint8_t field_index[PTO_BUF_LEN_MAX] = {0};
```

### 第3页

```
uint8_t pto_len = values[0];
if (pto_len != num)
printf("pto_len error:%d , data_len:%d\n", pto_len, num);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
printf("pto_id error:%d, func_id:%d\n", pto_id, PTO_FUNC_ID);
return;
int x = values[2];
int y = values[3];
```

### 第4页

```
2. STM32烧录例程生成的hex文件。
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到人体时，串口助手就会打印出k230传输给stm32的信息。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
```


## 18.多主控通讯（另购）\STM32-K230\11.stm32_k230手掌检测\stm32_k230手掌检测.pdf

**页数:** 5

### 第1页

```
stm32_k230手掌检测
stm32_k230手掌检测
k230和stm32通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和stm32通信
1. 实验前提
本教程使用的是STM32F103C8T6开发板，对应例程路径为【14.export\STM32-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
printf("pto error:pto_head=0x%02x , pto_tail=0x%02x\n", pto_head,
pto_tail);
return;
uint8_t data_index = 1;
uint8_t field_index[PTO_BUF_LEN_MAX] = {0};
```

### 第3页

```
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
printf("pto_id error:%d, func_id:%d\n", pto_id, PTO_FUNC_ID);
return;
int x = values[2];
int y = values[3];
int w = values[4];
int h = values[5];
printf("hand:x:%d, y:%d, w:%d, h:%d\n", x, y, w, h);
以上函数为解析K230数据的函数，只有符合特定协议才可以解析出对应的数据。
```

### 第4页

```
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到手掌时，串口助手就会打印出k230传输给stm32的信息。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
```


## 18.多主控通讯（另购）\STM32-K230\12.stm32_k230手势识别\stm32_k230手势识别.pdf

**页数:** 5

### 第1页

```
stm32_k230手势识别
stm32_k230手势识别
k230和stm32通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和stm32通信
1. 实验前提
本教程使用的是STM32F103C8T6开发板，对应例程路径为【14.export\STM32-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
printf("pto error:pto_head=0x%02x , pto_tail=0x%02x\n", pto_head,
pto_tail);
return;
uint8_t data_index = 1;
uint8_t field_index[PTO_BUF_LEN_MAX] = {0};
```

### 第3页

```
uint8_t pto_len = values[0];
if (pto_len != num)
printf("pto_len error:%d , data_len:%d\n", pto_len, num);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
printf("pto_id error:%d, func_id:%d\n", pto_id, PTO_FUNC_ID);
return;
printf("gesture:'%s'\n", msg);
以上函数为解析K230数据的函数，只有符合特定协议才可以解析出对应的数据。
```

### 第4页

```
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到手掌，并且手掌做出对应手势时，串口助手就会打印出k230传输给
stm32的信息。
gesture：是手势信息，向上‘UP’,向下‘DOWN’，向左‘LEFT’，向右‘RIGHT’，中间‘MIDDLE’
```


## 18.多主控通讯（另购）\STM32-K230\13.stm32_k230OCR字符识别\stm32_k230OCR字符识别.pdf

**页数:** 5

### 第1页

```
stm32_k230OCR字符识别
stm32_k230OCR字符识别
k230和stm32通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和stm32通信
1. 实验前提
本教程使用的是STM32F103C8T6开发板，对应例程路径为【14.export\STM32-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
printf("pto error:pto_head=0x%02x , pto_tail=0x%02x\n", pto_head,
pto_tail);
return;
uint8_t data_index = 1;
uint8_t field_index[PTO_BUF_LEN_MAX] = {0};
```

### 第3页

```
uint8_t pto_len = values[0];
if (pto_len != num)
printf("pto_len error:%d , data_len:%d\n", pto_len, num);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
printf("pto_id error:%d, func_id:%d\n", pto_id, PTO_FUNC_ID);
return;
printf("ocr_rec:'%s'\n", msg);
以上函数为解析K230数据的函数，只有符合特定协议才可以解析出对应的数据。
```

### 第4页

```
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到字符，串口助手就会打印出k230传输给stm32的信息。
msg：是ocr字符信息。
```


## 18.多主控通讯（另购）\STM32-K230\14.stm32_k230物体检测\stm32_k230物体检测.pdf

**页数:** 5

### 第1页

```
stm32_k230物体检测
stm32_k230物体检测
k230和stm32通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和stm32通信
1. 实验前提
本教程使用的是STM32F103C8T6开发板，对应例程路径为【14.export\STM32-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
printf("pto error:pto_head=0x%02x , pto_tail=0x%02x\n", pto_head,
pto_tail);
return;
uint8_t data_index = 1;
uint8_t field_index[PTO_BUF_LEN_MAX] = {0};
```

### 第3页

```
uint8_t pto_len = values[0];
if (pto_len != num)
printf("pto_len error:%d , data_len:%d\n", pto_len, num);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
printf("pto_id error:%d, func_id:%d\n", pto_id, PTO_FUNC_ID);
return;
int x = values[2];
int y = values[3];
```

### 第4页

```
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到物体时，串口助手就会打印出k230传输给stm32的信息。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
msg：是物体的类型
```


## 18.多主控通讯（另购）\STM32-K230\15.stm32_k230目标跟踪\stm32_k230目标跟踪.pdf

**页数:** 6

### 第1页

```
stm32_k230目标跟踪
stm32_k230目标跟踪
k230和stm32通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和stm32通信
1. 实验前提
本教程使用的是STM32F103C8T6开发板，对应例程路径为【14.export\STM32-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
printf("pto error:pto_head=0x%02x , pto_tail=0x%02x\n", pto_head,
pto_tail);
return;
uint8_t data_index = 1;
uint8_t field_index[PTO_BUF_LEN_MAX] = {0};
```

### 第3页

```
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
printf("pto_id error:%d, func_id:%d\n", pto_id, PTO_FUNC_ID);
return;
int x = values[2];
int y = values[3];
int w = values[4];
int h = values[5];
printf("tracker:x:%d, y:%d, w:%d, h:%d\n", x, y, w, h);
以上函数为解析K230数据的函数，只有符合特定协议才可以解析出对应的数据。
```

### 第4页

```
注意：请不要快速的移动待追踪的物体，否则会无法正确追踪
2. STM32烧录例程生成的hex文件。
```


## 18.多主控通讯（另购）\STM32-K230\16.stm32_k230自学习物体识别\stm32_k230自学习物体识别.pdf

**页数:** 5

### 第1页

```
stm32_k230自学习物体识别
stm32_k230自学习物体识别
k230和stm32通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和stm32通信
1. 实验前提
本教程使用的是STM32F103C8T6开发板，对应例程路径为【14.export\STM32-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
printf("pto error:pto_head=0x%02x , pto_tail=0x%02x\n", pto_head,
pto_tail);
return;
uint8_t data_index = 1;
uint8_t field_index[PTO_BUF_LEN_MAX] = {0};
```

### 第3页

```
uint8_t pto_len = values[0];
if (pto_len != num)
printf("pto_len error:%d , data_len:%d\n", pto_len, num);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
printf("pto_id error:%d, func_id:%d\n", pto_id, PTO_FUNC_ID);
return;
float score = values[3]/100.0;
printf("category:'%s', score:%.2f\n", msg, score);
```

### 第4页

```
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到物体时，串口助手就会打印出k230传输给stm32的信息。
category：是识别出来的名称
score：是分数
```


## 18.多主控通讯（另购）\STM32-K230\17.stm32_k230车牌识别\stm32_k230车牌识别.pdf

**页数:** 5

### 第1页

```
stm32_k230车牌识别
stm32_k230车牌识别
k230和stm32通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和stm32通信
1. 实验前提
本教程使用的是STM32F103C8T6开发板，对应例程路径为【14.export\STM32-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
printf("pto error:pto_head=0x%02x , pto_tail=0x%02x\n", pto_head,
pto_tail);
return;
uint8_t data_index = 1;
uint8_t field_index[PTO_BUF_LEN_MAX] = {0};
```

### 第3页

```
uint8_t pto_len = values[0];
if (pto_len != num)
printf("pto_len error:%d , data_len:%d\n", pto_len, num);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
printf("pto_id error:%d, func_id:%d\n", pto_id, PTO_FUNC_ID);
return;
printf("licence_rec:'%s'\n", msg);
以上函数为解析K230数据的函数，只有符合特定协议才可以解析出对应的数据。
```

### 第4页

```
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到字符，串口助手就会打印出k230传输给stm32的信息。
licence_rec：msg是车牌字符信息。
```


## 18.多主控通讯（另购）\STM32-K230\2.stm32_k230条形码识别\stm32_k230条形码识别.pdf

**页数:** 5

### 第1页

```
stm32_k230条形码识别
stm32_k230条形码识别
k230和stm32通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和stm32通信
1. 实验前提
本教程使用的是STM32F103C8T6开发板，对应例程路径为【14.export\STM32-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
printf("pto error:pto_head=0x%02x , pto_tail=0x%02x\n", pto_head,
pto_tail);
return;
uint8_t data_index = 1;
uint8_t field_index[PTO_BUF_LEN_MAX] = {0};
```

### 第3页

```
uint8_t pto_len = values[0];
if (pto_len != num)
printf("pto_len error:%d , data_len:%d\n", pto_len, num);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
printf("pto_id error:%d, func_id:%d\n", pto_id, PTO_FUNC_ID);
return;
int x = values[2];
int y = values[3];
```

### 第4页

```
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到条形码时，串口助手就会打印出k230传输给stm32的信息。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
msg：是条形码的内容
```


## 18.多主控通讯（另购）\STM32-K230\3.stm32_k230二维码识别\stm32_k230二维码识别.pdf

**页数:** 5

### 第1页

```
stm32_k230二维码识别
stm32_k230二维码识别
k230和stm32通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和stm32通信
1. 实验前提
本教程使用的是STM32F103C8T6开发板，对应例程路径为【14.export\STM32-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
printf("pto error:pto_head=0x%02x , pto_tail=0x%02x\n", pto_head,
pto_tail);
return;
uint8_t data_index = 1;
uint8_t field_index[PTO_BUF_LEN_MAX] = {0};
```

### 第3页

```
uint8_t pto_len = values[0];
if (pto_len != num)
printf("pto_len error:%d , data_len:%d\n", pto_len, num);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
printf("pto_id error:%d, func_id:%d\n", pto_id, PTO_FUNC_ID);
return;
int x = values[2];
int y = values[3];
```

### 第4页

```
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到二维码时，串口助手就会打印出k230传输给stm32的信息。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
msg：是二维码的内容
```


## 18.多主控通讯（另购）\STM32-K230\4.stm32_k230Apriltag码识别\stm32_k230Apriltag码识别.pdf

**页数:** 5

### 第1页

```
stm32_k230Apriltag码识别
stm32_k230Apriltag码识别
k230和stm32通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和stm32通信
1. 实验前提
本教程使用的是STM32F103C8T6开发板，对应例程路径为【14.export\STM32-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
printf("pto error:pto_head=0x%02x , pto_tail=0x%02x\n", pto_head,
pto_tail);
return;
uint8_t data_index = 1;
uint8_t field_index[PTO_BUF_LEN_MAX] = {0};
```

### 第3页

```
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
printf("pto_id error:%d, func_id:%d\n", pto_id, PTO_FUNC_ID);
return;
int x = values[2];
int y = values[3];
int w = values[4];
int h = values[5];
int id = values[6];
int degrees = values[7];
```

### 第4页

```
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到apriltag码时，串口助手就会打印出k230传输给stm32的信息。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
id：是apriltag的标签编号
degrees：是 apriltag的旋转角度
```


## 18.多主控通讯（另购）\STM32-K230\5.stm32_k230DM码识别\stm32_k230DM码识别.pdf

**页数:** 5

### 第1页

```
stm32_k230DM码识别
stm32_k230DM码识别
k230和stm32通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和stm32通信
1. 实验前提
本教程使用的是STM32F103C8T6开发板，对应例程路径为【14.export\STM32-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
printf("pto error:pto_head=0x%02x , pto_tail=0x%02x\n", pto_head,
pto_tail);
return;
uint8_t data_index = 1;
uint8_t field_index[PTO_BUF_LEN_MAX] = {0};
```

### 第3页

```
uint8_t pto_len = values[0];
if (pto_len != num)
printf("pto_len error:%d , data_len:%d\n", pto_len, num);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
printf("pto_id error:%d, func_id:%d\n", pto_id, PTO_FUNC_ID);
return;
int x = values[2];
int y = values[3];
```

### 第4页

```
2. STM32烧录例程生成的hex文件。
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到DM码时，串口助手就会打印出k230传输给stm32的信息。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
```


## 18.多主控通讯（另购）\STM32-K230\6.stm32_k230人脸检测\stm32_k230人脸检测.pdf

**页数:** 5

### 第1页

```
stm32_k230人脸检测
stm32_k230人脸检测
k230和stm32通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和stm32通信
1. 实验前提
本教程使用的是STM32F103C8T6开发板，对应例程路径为【14.export\STM32-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
printf("pto error:pto_head=0x%02x , pto_tail=0x%02x\n", pto_head,
pto_tail);
return;
uint8_t data_index = 1;
uint8_t field_index[PTO_BUF_LEN_MAX] = {0};
```

### 第3页

```
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
printf("pto_id error:%d, func_id:%d\n", pto_id, PTO_FUNC_ID);
return;
int x = values[2];
int y = values[3];
int w = values[4];
int h = values[5];
printf("face:x:%d, y:%d, w:%d, h:%d\n", x, y, w, h);
以上函数为解析K230数据的函数，只有符合特定协议才可以解析出对应的数据。
```

### 第4页

```
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到人脸时，串口助手就会打印出k230传输给stm32的信息。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
```


## 18.多主控通讯（另购）\STM32-K230\7.stm32_k230注视方向\stm32_k230注视方向.pdf

**页数:** 5

### 第1页

```
stm32_k230注视方向
stm32_k230注视方向
k230和stm32通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和stm32通信
1. 实验前提
本教程使用的是STM32F103C8T6开发板，对应例程路径为【14.export\STM32-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
printf("pto error:pto_head=0x%02x , pto_tail=0x%02x\n", pto_head,
pto_tail);
return;
uint8_t data_index = 1;
uint8_t field_index[PTO_BUF_LEN_MAX] = {0};
```

### 第3页

```
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
printf("pto_id error:%d, func_id:%d\n", pto_id, PTO_FUNC_ID);
return;
int x0 = values[2];
int y0 = values[3];
int x1 = values[4];
int y1 = values[5];
printf("eye:x0:%d, y0:%d, x1:%d, y1:%d\n", x0, y0, x1, y1);
以上函数为解析K230数据的函数，只有符合特定协议才可以解析出对应的数据。
```

### 第4页

```
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到人脸时，串口助手就会打印出k230传输给stm32的信息。
x0：是眼睛起始的横坐标
y0：是眼睛起始的纵坐标
x1：是注视方向的横坐标
y1：是注视方向的纵坐标
```


## 18.多主控通讯（另购）\STM32-K230\8.stm32_k230人脸识别\stm32_k230人脸识别.pdf

**页数:** 5

### 第1页

```
stm32_k230人脸识别
stm32_k230人脸识别
k230和stm32通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和stm32通信
1. 实验前提
本教程使用的是STM32F103C8T6开发板，对应例程路径为【14.export\STM32-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
printf("pto error:pto_head=0x%02x , pto_tail=0x%02x\n", pto_head,
pto_tail);
return;
uint8_t data_index = 1;
uint8_t field_index[PTO_BUF_LEN_MAX] = {0};
```

### 第3页

```
uint8_t pto_len = values[0];
if (pto_len != num)
printf("pto_len error:%d , data_len:%d\n", pto_len, num);
return;
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
printf("pto_id error:%d, func_id:%d\n", pto_id, PTO_FUNC_ID);
return;
int x = values[2];
int y = values[3];
```

### 第4页

```
2. STM32烧录例程生成的hex文件。
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到人脸时，串口助手就会打印出k230传输给stm32的信息。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
```


## 18.多主控通讯（另购）\STM32-K230\9.stm32_k230人体检测\stm32_k230人体检测.pdf

**页数:** 5

### 第1页

```
stm32_k230人体检测
stm32_k230人体检测
k230和stm32通信
1. 实验前提
2. 实验接线
3. 主要代码讲解
4. 实验现象
k230和stm32通信
1. 实验前提
本教程使用的是STM32F103C8T6开发板，对应例程路径为【14.export\STM32-
```

### 第2页

```
3. 主要代码讲解
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
printf("pto error:pto_head=0x%02x , pto_tail=0x%02x\n", pto_head,
pto_tail);
return;
uint8_t data_index = 1;
uint8_t field_index[PTO_BUF_LEN_MAX] = {0};
```

### 第3页

```
uint8_t pto_id = values[1];
if (pto_id != PTO_FUNC_ID)
printf("pto_id error:%d, func_id:%d\n", pto_id, PTO_FUNC_ID);
return;
int x = values[2];
int y = values[3];
int w = values[4];
int h = values[5];
printf("person:x:%d, y:%d, w:%d, h:%d\n", x, y, w, h);
以上函数为解析K230数据的函数，只有符合特定协议才可以解析出对应的数据。
```

### 第4页

```
3. 串口助手设置成如图的界面
4. 当K230摄像头画面识别到人体时，串口助手就会打印出k230传输给stm32的信息。
x：是识别出来框左上角的横坐标
y：是识别出来框左上角的纵坐标
w：是识别出来框的宽度
h：是识别出来框的长度
```


## 19.拓展案例(另购)\二维电动云台结合K230应用案例\3.云台水果分拣\水果分拣.pdf

**页数:** 11

### 第1页

```
请先阅读⼆⼗四路舵机驱动板以及stm32⼊⻔教程⾥⾯的资料，了解清楚如何烧录程序、⼊⻔stm32的基础。这
样⽅便学习和烧录后⾯的程序。
k230 x1
24路舵机驱动板 x1
7.4v电池 x1 购买
铝合⾦板 x1购买
摆放位置如图所⽰，可以选择我们的铝基板⻋架作为固定k230和云台的底板，也可以⾃⾏选择能固定的底板，底
盘可以㬵给粘住以免云台动的幅度⼤导致偏移，k230固定在⼆维云台上⾯,⽤电池的时候如果云台转动幅度过⼤可以适
度减⼩pid参数。
```

### 第2页

```
⾸先按照⼆维云台安装教程搭建好⼆维云台
⼆维云台 24路舵机驱动板
X轴舵机 S1
Y轴舵机 S2
K230视觉模块 24路电机驱动板
GND GND
TX RX3
RX TX3
注意:插舵机的线时⼀定要将⻩⾊线对准24路舵机驱动板的⻩⾊GPIO⼝，褐⾊线对准24路舵机驱动板的⿊⾊GPIO
```

### 第3页

```
关键代码解析
5.K230
本节我们将使⽤基于yolov5训练的分类模型，来进⾏简单的⽔果分类
注：训练需要GPU环境，且具有⼀定的操作难度
```

### 第4页

```

```


## 19.拓展案例(另购)\二维电动云台结合K230应用案例\4.云台石头剪刀布\石头剪刀布.pdf

**页数:** 14

### 第1页

```
请先阅读⼆⼗四路舵机驱动板以及stm32⼊⻔教程⾥⾯的资料，了解清楚如何烧录程序、⼊⻔stm32的基础。这
样⽅便学习和烧录后⾯的程序。
k230 x1
24路舵机驱动板 x1
7.4v电池 x1 购买
铝合⾦板 x1购买
摆放位置如图所⽰，可以选择我们的铝基板⻋架作为固定k230和云台的底板，也可以⾃⾏选择能固定的底板，底
盘可以㬵给粘住以免云台动的幅度⼤导致偏移，k230固定在⼆维云台上⾯,⽤电池的时候如果云台转动幅度过⼤可以适
度减⼩pid参数。
```

### 第2页

```
⾸先按照⼆维云台安装教程搭建好⼆维云台
⼆维云台 24路舵机驱动板
X轴舵机 S1
Y轴舵机 S2
K230视觉模块 24路电机驱动板
GND GND
TX RX3
RX TX3
注意:插舵机的线时⼀定要将⻩⾊线对准24路舵机驱动板的⻩⾊GPIO⼝，褐⾊线对准24路舵机驱动板的⿊⾊GPIO
```

### 第3页

```
关键代码解析
5.K230
这是⼀个基于⼿势识别的猜拳游戏程序。主要包含以下⼏个部分:
1. ⼿掌检测类 (HandDetApp) 和⼿势关键点分类类 (HandKPClassApp)
这两个类分别实现了⼿掌检测和⼿势关键点识别的功能,为猜拳游戏提供底层⽀持。
它们封装了图像预处理、模型推理和后处理等操作,为上层逻辑提供统⼀的接⼝。
2. 猜拳游戏类 (FingerGuess)
这个类负责整个猜拳游戏的执⾏逻辑。
它会⾸先调⽤⼿掌检测和关键点分类模型,获取⽤⼾当前的⼿势。
然后根据不同的游戏模式(必赢、必输、多局),⽣成对应的电脑出拳,并判断胜负。
```

### 第4页

```
代码详细结构
1. 初始化阶段/Initialization Phase:
加载检测和识别模型/Load detection and recognition models
设置各种参数/Set parameters
初始化检测器和⼿势识别模块/Initialize detector and gesture recognition
初始化游戏相关变量/Initialize game-related variables
2. ⼿掌检测流程/Hand Detection Flow:
运⾏⼿掌检测/Run hand detection
过滤检测结果/Filter detection boxes
传递给⼿势识别模块/Pass to gesture recognition
```


## 19.拓展案例(另购)\二维电动云台结合K230应用案例\5.云台手势识别\手势识别.pdf

**页数:** 14

### 第1页

```
请先阅读⼆⼗四路舵机驱动板以及stm32⼊⻔教程⾥⾯的资料，了解清楚如何烧录程序、⼊⻔stm32的基础。这
样⽅便学习和烧录后⾯的程序。
k230 x1
24路舵机驱动板 x1
7.4v电池 x1 购买
铝合⾦板 x1购买
摆放位置如图所⽰，可以选择我们的铝基板⻋架作为固定k230和云台的底板，也可以⾃⾏选择能固定的底板，底
盘可以㬵给粘住以免云台动的幅度⼤导致偏移，k230固定在⼆维云台上⾯,⽤电池的时候如果云台转动幅度过⼤可以适
度减⼩pid参数。
```

### 第2页

```
⾸先按照⼆维云台安装教程搭建好⼆维云台
⼆维云台 24路舵机驱动板
X轴舵机 S1
Y轴舵机 S2
K230视觉模块 24路电机驱动板
GND GND
TX RX3
RX TX3
注意:插舵机的线时⼀定要将⻩⾊线对准24路舵机驱动板的⻩⾊GPIO⼝，褐⾊线对准24路舵机驱动板的⿊⾊GPIO
```

### 第3页

```
关键代码解析
5.K230
def run(self, input_np):
运行手势识别 / Run gesture recognition
参数 / Parameter:
input_np: 输入图像 / Input image
返回 / Returns:
根据当前状态返回检测结果或识别结果 / Returns detection or recognition results based on
current state
if self.cur_state == self.TRIGGER:
```

### 第4页

```
参数 / Parameters:
pl: 绘图层对象 / Drawing layer object
output1: 第一阶段输出(检测框) / First stage output (detection boxes)
output2: 第二阶段输出(关键点和手势) / Second stage output (keypoints and gestures)
# 清空绘图缓存 / Clear drawing cache
pl.osd_img.clear()
draw_img_np = np.zeros((self.display_size[1], self.display_size[0], 4),
dtype=np.uint8)
draw_img = image.Image(self.display_size[0], self.display_size[1],
image.ARGB8888, alloc=image.ALLOC_REF, data=draw_img_np)
```


## 19.拓展案例(另购)\二维电动云台结合K230应用案例\6.云台人体识别报警\人体识别警报.pdf

**页数:** 18

### 第1页

```
⼈体识别报警追踪
请先阅读⼆⼗四路舵机驱动板以及stm32⼊⻔教程⾥⾯的资料，了解清楚如何烧录程序、⼊⻔stm32的基础。这
样⽅便学习和烧录后⾯的程序。
k230 x1
24路舵机驱动板 x1
7.4v电池 x1 购买
铝合⾦板 x1购买
摆放位置如图所⽰，可以选择我们的铝基板⻋架作为固定k230和云台的底板，也可以⾃⾏选择能固定的底板，底
盘可以㬵给粘住以免云台动的幅度⼤导致偏移，k230固定在⼆维云台上⾯,⽤电池的时候如果云台转动幅度过⼤可以适
度减⼩pid参数。
```

### 第2页

```
⾸先按照⼆维云台安装教程搭建好⼆维云台
⼆维云台 24路舵机驱动板
X轴舵机 S1
Y轴舵机 S2
K230视觉模块 24路电机驱动板
GND GND
TX RX3
RX TX3
注意:插舵机的线时⼀定要将⻩⾊线对准24路舵机驱动板的⻩⾊GPIO⼝，褐⾊线对准24路舵机驱动板的⿊⾊GPIO
```

### 第3页

```
关键代码解析
5.K230
主程序流程：
初始化PipeLine
创建PipeLine实例
执⾏Demo函数
Demo执⾏流程：
初始化参数（模型路径、阈值等）
初始化⼈体检测类
进⼊主循环处理图像
```

### 第4页

```
person_det = None
buzzer = YbBuzzer()
last_cx = 0
last_cy = 0
# uart = None
uart = YbUart(baudrate=115200)
pto = YbProtocol()
def conversion_postion(x,y):
if x > 510:
x_h = 255
```


## 01.快速入门\4. 离线运行例程\离线运行例程.pdf

**页数:** 1

### 第1页

```
通过前文提到的方式，我们成功的让K230在在线状态下（连接CanMV IDE）运行了一份人脸检测的代
码，此时代码并没有保存在K230上。
在实际场景中，我们经常需要将代码离线保存在K230中，并且希望K230在通电后就能自动运行相应的
这时候我们只需要在CanMV IDE中，点击工具栏的 【Save open script to CanMV board (as
main.py)】即可
1. 请在代码停止运行的情况下点击该按钮，否则可能保存失败
2. 如果希望删除自动运行的程序，只需要删除K230的/sdcard/目录下的main.py这个文件即可
```



## 绘制圆形

**源文件:** 2.绘制圆形/绘制圆形.pdf

**页数:** 3

### 第1页

```
API 文档
draw_circle
例程运行效果
本节我们介绍绘制线条的draw_circle()方法
API 文档
draw_circle
image.draw_circle(x, y, radius[, color[, thickness=1[, fill=False]]])
在图像上绘制一个圆形。参数可以分别传入 x, y, radius，也可以作为元组 (x, y, radius) 一起
color: 表示颜色的 RGB888 元组，适用于灰度或 RGB565 图像，默认为白色。对于灰度图像，还
可以传递像素值（范围 0-255）；对于 RGB565 图像，可以传递字节翻转的 RGB565 值。
thickness: 控制圆形边框的像素宽度，默认为 1。
fill: 设置为 True 时，将填充圆形内部，默认为 False。
该方法返回图像对象，允许通过链式调用其他方法。
# Import required modules
# 导入所需的模块
import time, os, urandom, sys, math
# Import display and media related modules
# 导入显示和媒体相关模块
from media.display import *
from media.media import *
```

### 第2页

```
# Create main background image with white color
# 创建白色背景的主图像
img = image.Image(DISPLAY_WIDTH, DISPLAY_HEIGHT, image.ARGB8888)
img.clear()
img.draw_rectangle(0, 0, DISPLAY_WIDTH, DISPLAY_HEIGHT,color=
(255,255,255),fill=True)
# Initialize display with ST7701 driver
# 使用ST7701驱动初始化显示器
Display.init(Display.ST7701, width = DISPLAY_WIDTH, height = DISPLAY_HEIGHT,
to_ide = True)
# Initialize media manager
# 初始化媒体管理器
MediaManager.init()
img.draw_circle(320, 240, 150, color=(50, 50, 50), thickness=8) # 外圈
img.draw_circle(320, 240, 130, color=(80, 80, 80), thickness=5) # 内圈
# 中心轮毂
img.draw_circle(320, 240, 40, color=(100, 100, 100), fill=True) # 填充
img.draw_circle(320, 240, 40, color=(50, 50, 50), thickness=3) # 轮毂边
img.draw_circle(320, 240, 15, color=(30, 30, 30), fill=True) # 轮毂中
for i in range(8):
```

### 第3页

```
# Cleanup and deinitialize display
# 清理并反初始化显示器
Display.deinit()
os.exitpoint(os.EXITPOINT_ENABLE_SLEEP)
time.sleep_ms(100)
# Release media resources
# 释放媒体资源
MediaManager.deinit()
if __name__ == "__main__":
# Enable exit points and run display test
# 启用退出点并运行显示测试
os.exitpoint(os.EXITPOINT_ENABLE)
display_test()
例程运行效果
可以看到，我们在屏幕的中心用圆形绘制了一个类似于“机械轴承”或者“车轮”的图形
```


## 绘制矩形

**源文件:** 3.绘制矩形/绘制矩形.pdf

**页数:** 3

### 第1页

```
API 文档
draw_rectangle
例程运行效果
本节我们介绍绘制线条的draw_rectangle()方法
API 文档
draw_rectangle
image.draw_rectangle(x, y, w, h[, color[, thickness=1[, fill=False]]])
在图像上绘制一个矩形。可以分别传入参数 x, y, w, h，也可以作为元组 (x, y, w, h) 一起传
color: 表示颜色的 RGB888 元组，适用于灰度或 RGB565 图像，默认为白色。对于灰度图像，还
可以传递像素值（范围 0-255）；对于 RGB565 图像，可以传递字节翻转的 RGB565 值。
thickness: 控制矩形边框的像素宽度，默认为 1。
fill: 设置为 True 时，将填充矩形内部，默认为 False。
该方法返回图像对象，允许通过链式调用其他方法。
不支持压缩图像和 Bayer 格式图像。
# Import required modules
# 导入所需的模块
import time, os, urandom, sys, math
# Import display and media related modules
# 导入显示和媒体相关模块
from media.display import *
```

### 第2页

```
# Create main background image with white color
# 创建白色背景的主图像
img = image.Image(DISPLAY_WIDTH, DISPLAY_HEIGHT, image.ARGB8888)
img.clear()
img.draw_rectangle(0, 0, DISPLAY_WIDTH, DISPLAY_HEIGHT,color=
(255,255,255),fill=True)
# Initialize display with ST7701 driver
# 使用ST7701驱动初始化显示器
Display.init(Display.ST7701, width = DISPLAY_WIDTH, height = DISPLAY_HEIGHT,
to_ide = True)
# Initialize media manager
# 初始化媒体管理器
MediaManager.init()
# 主要的装饰性矩形图案 - 居中调整
# 使用不同深浅的天蓝色营造层次感
# 深色天蓝色 - 中央水平线
img.draw_rectangle(120, 160, 400, 160, color=(0, 191, 255), thickness=2)
# 左侧装饰性小矩形
img.draw_rectangle(120, 160, 50, 50, color=(135, 206, 235), fill=True)
# 浅天蓝色
```

### 第3页

```
except BaseException as e:
print(f"Exception {e}")
# Cleanup and deinitialize display
# 清理并反初始化显示器
Display.deinit()
os.exitpoint(os.EXITPOINT_ENABLE_SLEEP)
time.sleep_ms(100)
# Release media resources
# 释放媒体资源
MediaManager.deinit()
if __name__ == "__main__":
# Enable exit points and run display test
# 启用退出点并运行显示测试
os.exitpoint(os.EXITPOINT_ENABLE)
display_test()
例程运行效果
```


## 绘制椭圆

**源文件:** 4.绘制椭圆/绘制椭圆.pdf

**页数:** 3

### 第1页

```
例程运行效果
本节我们介绍绘制椭圆的draw_ellipse()方法
draw_ellipse函数可实现在图像上绘制一个椭圆。
image.draw_ellipse(cx, cy, rx, ry, color, thickness=1)
cx, cy：椭圆中心的坐标。
rx, ry：椭圆的半径（x轴和y轴方向）。
color：椭圆的颜色。
thickness：椭圆边框的厚度（默认为1）。
详情请参考OpenMV的官方文档
# Import required modules
# 导入所需的模块
import time, os, urandom, sys, math
# Import display and media related modules
# 导入显示和媒体相关模块
from media.display import *
from media.media import *
from random import randint
# Define display resolution constants
# 定义显示分辨率常量
DISPLAY_WIDTH = 640
```

### 第2页

```
img.clear()
img.draw_rectangle(0, 0, DISPLAY_WIDTH, DISPLAY_HEIGHT,color=
(255,255,255),fill=True)
# Initialize display with ST7701 driver
# 使用ST7701驱动初始化显示器
Display.init(Display.ST7701, width = DISPLAY_WIDTH, height = DISPLAY_HEIGHT,
to_ide = True)
# Initialize media manager
# 初始化媒体管理器
MediaManager.init()
for i in range(10):
x = randint(0, 2 * img.width()) - img.width() // 2
y = randint(0, 2 * img.height()) - img.height() // 2
rx = randint(0, max(img.height(), img.width()) // 2)
ry = randint(0, max(img.height(), img.width()) // 2)
rot = randint(0, 360)
r = randint(0, 127) + 128
g = randint(0, 127) + 128
b = randint(0, 127) + 128
# 如果第一个参数是缩放器，则此方法需要传递x，y，半径x 和 半径y。
```

*(第3页为图片)*


## 绘制箭头

**源文件:** 5.绘制箭头/绘制箭头.pdf

**页数:** 3

### 第1页

```
API 文档
例程运行效果
本节我们介绍绘制线条的draw_arrow()方法
API 文档
image.draw_arrow(x0, y0, x1, y1[, color[, thickness=1]])
在图像上绘制从 (x0, y0) 到 (x1, y1) 的箭头。参数可以分别传入 x0, y0, x1, y1，也可以作为
元组 (x0, y0, x1, y1) 一起传递。
color: 表示颜色的 RGB888 元组，适用于灰度或 RGB565 图像，默认为白色。对于灰度图像，还
可以传递像素值（范围 0-255）；对于 RGB565 图像，可以传递字节翻转的 RGB565 值。
thickness: 控制箭头线条的像素宽度，默认为 1。
该方法返回图像对象，允许通过链式调用其他方法。
不支持压缩图像和 Bayer 格式图像。
# Import required modules
# 导入所需的模块
import time, os, urandom, sys, math
# Import display and media related modules
# 导入显示和媒体相关模块
from media.display import *
from media.media import *
# Define display resolution constants
```

### 第2页

```
# 创建白色背景的主图像
img = image.Image(DISPLAY_WIDTH, DISPLAY_HEIGHT, image.ARGB8888)
img.clear()
img.draw_rectangle(0, 0, DISPLAY_WIDTH, DISPLAY_HEIGHT,color=
(255,255,255),fill=True)
# Initialize display with ST7701 driver
# 使用ST7701驱动初始化显示器
Display.init(Display.ST7701, width = DISPLAY_WIDTH, height = DISPLAY_HEIGHT,
to_ide = True)
# Initialize media manager
# 初始化媒体管理器
MediaManager.init()
# 中央主要箭头，象征前进方向
img.draw_arrow(320, 200, 400, 200, color=(0, 191, 255), thickness=5) #
# 辅助箭头，增加层次感
img.draw_arrow(300, 180, 380, 180, color=(135, 206, 235), thickness=3)
# 浅天蓝色
img.draw_arrow(340, 220, 420, 220, color=(135, 206, 235), thickness=3)
# 浅天蓝色
# 对角线箭头，增加动感
```

### 第3页

```
except BaseException as e:
print(f"Exception {e}")
# Cleanup and deinitialize display
# 清理并反初始化显示器
Display.deinit()
os.exitpoint(os.EXITPOINT_ENABLE_SLEEP)
time.sleep_ms(100)
# Release media resources
# 释放媒体资源
MediaManager.deinit()
if __name__ == "__main__":
# Enable exit points and run display test
# 启用退出点并运行显示测试
os.exitpoint(os.EXITPOINT_ENABLE)
display_test()
例程运行效果
```


## 绘制十字准心

**源文件:** 6.绘制十字准心/绘制十字准心.pdf

**页数:** 3

### 第1页

```
绘制十字准心
绘制十字准心
API 文档
例程运行效果
本节我们介绍绘制十字准心的draw_cross()方法
API 文档
image.draw_cross(x, y[, color[, size=5[, thickness=1]]])
在图像上绘制一个十字标记。参数可以分别传入 x, y，也可以作为元组 (x, y) 一起传递。
color: 表示颜色的 RGB888 元组，适用于灰度或 RGB565 图像，默认为白色。对于灰度图像，还
可以传递像素值（范围 0-255）；对于 RGB565 图像，可以传递字节翻转的 RGB565 值。
size: 控制十字标记的大小，默认为 5。
thickness: 控制十字线条的像素宽度，默认为 1。
该方法返回图像对象，允许通过链式调用其他方法。
不支持压缩图像和 Bayer 格式图像。
# Import required modules
# 导入所需的模块
import time, os, urandom, sys, math
# Import display and media related modules
# 导入显示和媒体相关模块
from media.display import *
```

### 第2页

```
img = image.Image(DISPLAY_WIDTH, DISPLAY_HEIGHT, image.ARGB8888)
img.clear()
img.draw_rectangle(0, 0, DISPLAY_WIDTH, DISPLAY_HEIGHT,color=
(255,255,255),fill=True)
# Initialize display with ST7701 driver
# 使用ST7701驱动初始化显示器
Display.init(Display.ST7701, width = DISPLAY_WIDTH, height = DISPLAY_HEIGHT,
to_ide = True)
# Initialize media manager
# 初始化媒体管理器
MediaManager.init()
# 中心大十字 - 坐标调整为居中
img.draw_cross(320, 240, color=(0, 191, 255), size=40, thickness=3)
# 内圈小十字环绕 - 坐标调整为居中
for i in range(8):
angle = i * (360 / 8) # 均匀分布在圆周上
x = int(320 + 50 * math.cos(math.radians(angle)))
y = int(240 + 50 * math.sin(math.radians(angle)))
img.draw_cross(x, y, color=(135, 206, 235), size=15, thickness=2)
# 外圈更小的十字 - 坐标调整为居中
```

### 第3页

```
MediaManager.deinit()
if __name__ == "__main__":
# Enable exit points and run display test
# 启用退出点并运行显示测试
os.exitpoint(os.EXITPOINT_ENABLE)
display_test()
例程运行效果
可以看到，我们在屏幕的中心使用不同大小和不同色调的十字准心来构建一个放射状绘制了一个图形
```


## 绘制文字

**源文件:** 7.绘制文字/绘制文字.pdf

**页数:** 3

### 第1页

```
API 文档
draw_string_advanced
draw_string
例程运行效果
本节我们介绍绘制文字的draw_string_advanced方法
API 文档
【推荐使用】
draw_string_advanced
增强版 draw_string，支持中文显示，并允许用户通过 font 参数自定义字体。
image.draw_string_advanced(x, y, char_size, str, [color, font])
【不推荐使用】
draw_string
image.draw_string(x, y, text[, color[, scale=1[, x_spacing=0[, y_spacing=0[,
mono_space=True]]]]])
从图像的 (x, y) 位置开始绘制 8x10 大小的文本。参数可以分别传入 x, y，也可以作为元组 (x,
y) 一起传递。
text: 要绘制的字符串，换行符 \n、\r 或 \r\n 用于将光标移动到下一行。
color: 表示颜色的 RGB888 元组，适用于灰度或 RGB565 图像，默认为白色。对于灰度图像，还
可以传递像素值（范围 0-255）；对于 RGB565 图像，可以传递字节翻转的 RGB565 值。
scale: 控制文本的缩放比例，默认为 1。只能为整数。
```

### 第2页

```
# Import required modules
# 导入所需的模块
import time, os, urandom, sys, math
# Import display and media related modules
# 导入显示和媒体相关模块
from media.display import *
from media.media import *
# Define display resolution constants
# 定义显示分辨率常量
DISPLAY_WIDTH = 640
DISPLAY_HEIGHT = 480
def display_test():
Function to test display functionality
测试显示功能的函数
# Create main background image with white color
# 创建白色背景的主图像
img = image.Image(DISPLAY_WIDTH, DISPLAY_HEIGHT, image.ARGB8888)
img.clear()
img.draw_rectangle(0, 0, DISPLAY_WIDTH, DISPLAY_HEIGHT,color=
(255,255,255),fill=True)
```

### 第3页

```
# 释放媒体资源
MediaManager.deinit()
if __name__ == "__main__":
# Enable exit points and run display test
# 启用退出点并运行显示测试
os.exitpoint(os.EXITPOINT_ENABLE)
display_test()
例程运行效果
可以看到，我们在屏幕的中心用直线绘制了一个“Hello World”和“你好，世界！”的字符串
```


## 绘制关键点

**源文件:** 8.绘制关键点/绘制关键点.pdf

**页数:** 5

### 第1页

```
什么是关键点？
API 文档
例程运行效果
本节我们介绍绘制关键点的draw_keypoints方法
代码位于 [源码汇总 / 03.Drawing / 07.keypoints_drawing.py]
什么是关键点？
这里的关键点（keypoints）是指图像中的特征点，通常是图像中比较显著或者独特的点，具体来说：
特征点的特性：
这些点通常是图像中的角点、边缘交叉点等具有显著特征的位置
它们在图像的不同视角下都容易被识别
这些点的周围像素值变化较大，使其具有独特性
实际应用中的关键点可能是：
纹理丰富区域的特征点
图案中的显著交叉点
物体轮廓上的重要点
由于寻找关键点对性能消耗较大，所以我们减少了识别的区域，只识别屏幕最中心的部分的关键点
API 文档
image.find_keypoints([roi[, threshold=20[, normalized=False[, scale_factor=1.5[,
max_keypoints=100[, corner_detector=image.CORNER_AGAST]]]]]])
该函数从指定的 ROI 元组 (x, y, w, h) 中提取 ORB 关键点。您可以使用
```

### 第2页

```
roi 是感兴趣区域的矩形元组 (x, y, w, h)。若未指定，默认 ROI 为整个图像。操作范围仅限
于该区域内的像素。
threshold 控制提取关键点的数量（取值范围为 0-255）。对于默认的 AGAST 角点检测器，该值
应设为约 20；对于 FAST 角点检测器，该值应设为约 60 至 80。阈值越低，提取的角点越多。
normalized 是布尔值。若为 True，则在多分辨率下关闭关键点提取。若您不关心处理扩展问
题，且希望算法运行更快，则将其设置为 True。
scale_factor 是一个大于 1.0 的浮点数。较高的比例因子运行速度较快，但图像匹配效果相对较
差。理想值介于 1.35 和 1.5 之间。
max_keypoints 是关键点对象能够容纳的最大关键点数量。若关键点对象过大导致内存问题，请
适当降低该值。
corner_detector 是提取关键点所使用的角点检测器算法。可选值为 image.CORNER_FAST 或
image.CORNER_AGAST。FAST 角点检测器速度较快，但准确度较低。
注意： 此方法仅支持灰度图像。
image.draw_keypoints(keypoints[, color[, size=10[, thickness=1[, fill=False]]]])
在图像上绘制特征点。
color：指定颜色，适用于灰度或 RGB565 图像。默认为白色。对于灰度图像，可以传递灰度值
（0-255）；对于 RGB565 图像，可以传递反向字节序的 RGB565 值。
size：控制特征点的大小。
thickness：控制线条的粗细（以像素为单位）。
fill：如果为 True，则填充特征点。
```

### 第3页

```
# Configure channel 1 output format to 640x480 RGB565
# 配置通道1输出格式为640x480 RGB565
sensor.set_framesize(width=640, height=480, chn=CAM_CHN_ID_1)
sensor.set_pixformat(Sensor.RGB565, chn=CAM_CHN_ID_1)
sensor.set_framesize(width=640, height=480, chn=CAM_CHN_ID_0)
sensor.set_pixformat(Sensor.GRAYSCALE, chn=CAM_CHN_ID_0)
return sensor
def main():
Main function to run camera preview
运行摄像头预览的主函数
sensor = None
roi = (220, 140, 200, 200) # 从(110,70)开始，宽高都是100像素
# Initialize camera sensor
# 初始化摄像头传感器
sensor = init_sensor()
# Initialize virtual display with 640x480 resolution
# 初始化640x480分辨率的虚拟显示
Display.init(Display.VIRT, width=640, height=480, to_ide=True)
# Initialize media management
# 初始化媒体管理
```

### 第4页

```
size=8, # 特征点大小
thickness=4, # 线条粗细
fill=True # 填充特征点
# Display captured frame
# 显示捕获的帧
Display.show_image(img)
except KeyboardInterrupt:
print("User interrupted the program")
print("用户中断了程序")
except Exception as e:
print(f"An error occurred: {str(e)}")
print(f"发生错误: {str(e)}")
finally:
# Cleanup section
# 清理部分
# Stop sensor if initialized
# 如果传感器已初始化则停止
if isinstance(sensor, Sensor):
sensor.stop()
# Deinitialize display
```

*(第5页为图片)*


## 圆形检测

**源文件:** 3.圆形检测/圆形检测.pdf

**页数:** 5

### 第1页

```
例程实验效果简介
圆形检测函数
find_rects
例程实验效果简介
本节例程代码位于：【源码汇总 / 04.Detecting / 03.find_circles.py】
我们用CanMV IDE打开例程代码，将K230用usb连接到电脑上
点击CanMV IDE左下角的运行按钮，
将K230的摄像头对准线段
可以看到屏幕上会标记出画面中的圆形（如果没有屏幕就看帧缓冲区）
【K230识别结果】
```

### 第2页

```
本节我们要用的的外设主要是摄像头模块
线段检测由 K230中的 find_circles() 方法实现，该方法属于image模块
import time, os, sys
from media.sensor import *
from media.display import *
from media.media import *
# 设置图像捕获分辨率 / Set picture capture resolution
PICTURE_WIDTH = 400
PICTURE_HEIGHT = 240
# 显示模式："VIRT"用于无屏幕情况，"LCD"用于有屏幕情况
# Display mode: "VIRT" for virtual display, "LCD" for physical screen
DISPLAY_MODE = "LCD"
# 根据显示模式设置显示分辨率 / Set display resolution based on mode
if DISPLAY_MODE == "VIRT":
# 虚拟显示器模式(1920x1080) / Virtual display mode
DISPLAY_WIDTH = ALIGN_UP(1920, 16) # 确保宽度16字节对齐 / Ensure width is 16-
byte aligned
DISPLAY_HEIGHT = 1080
elif DISPLAY_MODE == "LCD":
DISPLAY_WIDTH = 640
```

### 第3页

```
def init_sensor():
"""初始化传感器 / Initialize sensor"""
sensor = Sensor(id=2)
sensor.reset()
sensor.set_framesize(width=PICTURE_WIDTH, height=PICTURE_HEIGHT,
chn=CAM_CHN_ID_0)
sensor.set_pixformat(Sensor.RGB565, chn=CAM_CHN_ID_0)
return sensor
def init_display():
"""初始化显示器 / Initialize display"""
if DISPLAY_MODE == "VIRT":
Display.init(Display.VIRT, width=DISPLAY_WIDTH, height=DISPLAY_HEIGHT,
fps=60)
elif DISPLAY_MODE == "LCD":
Display.init(Display.ST7701, width=DISPLAY_WIDTH, height=DISPLAY_HEIGHT,
to_ide=True)
def process_circles(img, circles):
"""处理检测到的圆形 / Process detected circles"""
print("【圆形信息 / Circle Statistics Start】")
for i, circle in enumerate(circles):
```

### 第4页

```
print(f"发生错误 / Error occurred: {e}")
finally:
# 清理资源 / Cleanup resources
if 'sensor' in locals() and isinstance(sensor, Sensor):
sensor.stop()
Display.deinit()
os.exitpoint(os.EXITPOINT_ENABLE_SLEEP)
time.sleep_ms(100)
MediaManager.deinit()
if __name__ == "__main__":
main()
支持两种显示模式：虚拟显示器(VIRT, 1920x1080)和LCD屏幕(640x480)
根据选择的显示模式设置相应的显示分辨率
核心功能函数
init_sensor(): 初始化摄像头传感器，设置图像分辨率和格式
init_display(): 根据显示模式初始化显示设备
process_circles(): 处理检测到的圆形，在图像上绘制并输出信息
持续捕获图像
在图像中检测圆形
在检测到的圆形位置绘制蓝色圆圈
```

*(第5页为图片)*


## AI字符识别

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\08.数字识别\\AI字符识别\\AI字符识别.pdf'


## AI手势识别

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\09.人脸检测\\AI手势识别\\AI手势识别.pdf'


## LVGL用户指南

**源文件:** 其它第三方文档/LVGL.pdf

**页数:** 995

### 第1页

```
LVGL Documentation 8.3
LVGL community
May 06, 2024
```

### 第2页

```
CONTENTS
1 Introduction 2
1.1 Keyfeatures . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 2
1.2 Requirements . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
1.3 License . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
1.4 Repositorylayout . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
1.5 Releasepolicy. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
1.6 FAQ . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4
2 Examples 8
2.1 Getstarted . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8
2.2 Styles . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 13
2.3 Animations . . . . . . . . . . . . . . . . . . . . 
```

### 第3页

```
5.6 Layers. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 378
5.7 Events. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 380
5.8 Inputdevices . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 388
5.9 Displays . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 398
5.10 Colors . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 404
5.11 Fonts . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 413
5.12 Images . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 420
5.13 Filesystem . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 433
5.14 Animations . . . . . . . . . . . . . . . . . . . . . . . . . . .
```

### 第4页

```
11.5 v8.3.73May2023 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 902
11.6 v8.3.63April2023 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 903
11.7 v8.3.57February2023 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 904
11.8 v8.3.415December2022 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 904
11.9 v8.3.306October2022 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 905
11.10 v8.3.227September2022 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 905
11.11 v8.3.125July2022 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 906
11.12 v8.3.06July2022 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 907
11.13 v8.2.031January2022 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
```

### 第5页

```
LVGLDocumentation8.3
PDFversion: LVGL.pdf
CONTENTS 1
```


## AI 人脸检测 (11.AI)

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\11.AI\\01.face_detect\\人脸检测\\人脸检测.pdf'


## AI 人脸检测480P

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\11.AI\\02.face_detect_480\\人脸检测480\\人脸检测480.pdf'


## AI 人脸关键点

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\11.AI\\03.face_landmark\\人脸关键点\\人脸关键点.pdf'


## AI 手势识别 (fingure)

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\11.AI\\04.fingure\\手势识别\\手势识别.pdf'


## AI 目标检测

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\11.AI\\05.obj_detect\\目标检测\\目标检测.pdf'


## AI 人体关键点

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\11.AI\\06.keypoint\\人体关键点\\人体关键点.pdf'


## AI 跌倒检测

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\11.AI\\07.falldown\\跌倒检测\\跌倒检测.pdf'


## AI 手掌识别

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\11.AI\\08.Hand_Recong\\手掌识别\\手掌识别.pdf'


## AI 笑脸检测

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\12.AI_expand\\01-smile\\笑脸检测\\笑脸检测.pdf'


## AI 身份证识别

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\12.AI_expand\\02-id_card\\身份证识别\\身份证识别.pdf'


## AI OCR字符识别

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\12.AI_expand\\03-ocr\\OCR字符识别\\OCR字符识别.pdf'


## AI 光照检测

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\12.AI_expand\\04-light\\光照检测\\光照检测.pdf'


## AI 眼球追踪

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\12.AI_expand\\05-eye\\眼球追踪\\眼球追踪.pdf'


## AI 口罩检测

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\12.AI_expand\\06-mask\\口罩检测\\口罩检测.pdf'


## 目标追踪

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\10.tracking\\目标追踪\\目标追踪.pdf'


## DVP摄像头

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\17.DVP\\DVP摄像头\\DVP摄像头.pdf'


## 云台-人脸追踪

**页数:** 11

### 第1页

```
请先阅读⼆⼗四路舵机驱动板以及stm32⼊⻔教程⾥⾯的资料，了解清楚如何烧录程序、⼊⻔stm32的基础。这
样⽅便学习和烧录后⾯的程序。
k230 x1
24路舵机驱动板 x1
7.4v电池 x1 购买
铝合⾦板 x1购买
摆放位置如图所⽰，可以选择我们的铝基板⻋架作为固定k230和云台的底板，也可以⾃⾏选择能固定的底板，底
盘可以㬵给粘住以免云台动的幅度⼤导致偏移，k230固定在⼆维云台上⾯,⽤电池的时候如果云台转动幅度过⼤可以适
度减⼩pid参数。
```

### 第2页

```
⾸先按照⼆维云台安装教程搭建好⼆维云台
⼆维云台 24路舵机驱动板
X轴舵机 S1
Y轴舵机 S2
K230视觉模块 24路电机驱动板
GND GND
TX RX3
RX TX3
注意:插舵机的线时⼀定要将⻩⾊线对准24路舵机驱动板的⻩⾊GPIO⼝，褐⾊线对准24路舵机驱动板的⿊⾊GPIO
```

### 第3页

```
关键代码解析
5.K230
导⼊关键依赖
from libs.PipeLine import PipeLine, ScopedTiming
# Pipeline是集成了摄像头、LCD屏幕显示等多媒体功能的模块，大大简化了调用摄像头和显示相关的操作
# Pipeline is a module that integrates multimedia functions like camera and LCD display,
greatly simplifying camera and display operations
# ScopedTiming是一个代码执行计时器，使用方法可以参考例程代码
# ScopedTiming is a code execution timer, refer to example code for usage
from libs.AIBase import AIBase
```


## 云台-颜色追踪

**页数:** 13

### 第1页

```
请先阅读⼆⼗四路舵机驱动板以及stm32⼊⻔教程⾥⾯的资料，了解清楚如何烧录程序、⼊⻔stm32的基础。这
样⽅便学习和烧录后⾯的程序。
k230 x1
24路舵机驱动板 x1
7.4v电池 x1 购买
铝合⾦板 x1购买
摆放位置如图所⽰，可以选择我们的铝基板⻋架作为固定k230和云台的底板，也可以⾃⾏选择能固定的底板，底
盘可以㬵给粘住以免云台动的幅度⼤导致偏移，k230固定在⼆维云台上⾯,⽤电池的时候如果云台转动幅度过⼤可以适
度减⼩pid参数。
```

### 第2页

```
⾸先按照⼆维云台安装教程搭建好⼆维云台
⼆维云台 24路舵机驱动板
X轴舵机 S1
Y轴舵机 S2
K230视觉模块 24路电机驱动板
GND GND
TX RX3
RX TX3
注意:插舵机的线时⼀定要将⻩⾊线对准24路舵机驱动板的⻩⾊GPIO⼝，褐⾊线对准24路舵机驱动板的⿊⾊GPIO
```

### 第3页

```
5.K230
import time, os, sys
from media.sensor import *
from media.display import *
from media.media import *
from libs.YbProtocol import YbProtocol
from ybUtils.YbUart import YbUart
# uart = None
uart = YbUart(baudrate=115200)
pto = YbProtocol()
```


## 云台-水果分拣

**页数:** 11

### 第1页

```
请先阅读⼆⼗四路舵机驱动板以及stm32⼊⻔教程⾥⾯的资料，了解清楚如何烧录程序、⼊⻔stm32的基础。这
样⽅便学习和烧录后⾯的程序。
k230 x1
24路舵机驱动板 x1
7.4v电池 x1 购买
铝合⾦板 x1购买
摆放位置如图所⽰，可以选择我们的铝基板⻋架作为固定k230和云台的底板，也可以⾃⾏选择能固定的底板，底
盘可以㬵给粘住以免云台动的幅度⼤导致偏移，k230固定在⼆维云台上⾯,⽤电池的时候如果云台转动幅度过⼤可以适
度减⼩pid参数。
```

### 第2页

```
⾸先按照⼆维云台安装教程搭建好⼆维云台
⼆维云台 24路舵机驱动板
X轴舵机 S1
Y轴舵机 S2
K230视觉模块 24路电机驱动板
GND GND
TX RX3
RX TX3
注意:插舵机的线时⼀定要将⻩⾊线对准24路舵机驱动板的⻩⾊GPIO⼝，褐⾊线对准24路舵机驱动板的⿊⾊GPIO
```

### 第3页

```
关键代码解析
5.K230
本节我们将使⽤基于yolov5训练的分类模型，来进⾏简单的⽔果分类
注：训练需要GPU环境，且具有⼀定的操作难度
```


## 云台-石头剪刀布

**页数:** 14

### 第1页

```
请先阅读⼆⼗四路舵机驱动板以及stm32⼊⻔教程⾥⾯的资料，了解清楚如何烧录程序、⼊⻔stm32的基础。这
样⽅便学习和烧录后⾯的程序。
k230 x1
24路舵机驱动板 x1
7.4v电池 x1 购买
铝合⾦板 x1购买
摆放位置如图所⽰，可以选择我们的铝基板⻋架作为固定k230和云台的底板，也可以⾃⾏选择能固定的底板，底
盘可以㬵给粘住以免云台动的幅度⼤导致偏移，k230固定在⼆维云台上⾯,⽤电池的时候如果云台转动幅度过⼤可以适
度减⼩pid参数。
```

### 第2页

```
⾸先按照⼆维云台安装教程搭建好⼆维云台
⼆维云台 24路舵机驱动板
X轴舵机 S1
Y轴舵机 S2
K230视觉模块 24路电机驱动板
GND GND
TX RX3
RX TX3
注意:插舵机的线时⼀定要将⻩⾊线对准24路舵机驱动板的⻩⾊GPIO⼝，褐⾊线对准24路舵机驱动板的⿊⾊GPIO
```

### 第3页

```
关键代码解析
5.K230
这是⼀个基于⼿势识别的猜拳游戏程序。主要包含以下⼏个部分:
1. ⼿掌检测类 (HandDetApp) 和⼿势关键点分类类 (HandKPClassApp)
这两个类分别实现了⼿掌检测和⼿势关键点识别的功能,为猜拳游戏提供底层⽀持。
它们封装了图像预处理、模型推理和后处理等操作,为上层逻辑提供统⼀的接⼝。
2. 猜拳游戏类 (FingerGuess)
这个类负责整个猜拳游戏的执⾏逻辑。
它会⾸先调⽤⼿掌检测和关键点分类模型,获取⽤⼾当前的⼿势。
然后根据不同的游戏模式(必赢、必输、多局),⽣成对应的电脑出拳,并判断胜负。
```


## 云台-人体识别报警

**页数:** 18

### 第1页

```
⼈体识别报警追踪
请先阅读⼆⼗四路舵机驱动板以及stm32⼊⻔教程⾥⾯的资料，了解清楚如何烧录程序、⼊⻔stm32的基础。这
样⽅便学习和烧录后⾯的程序。
k230 x1
24路舵机驱动板 x1
7.4v电池 x1 购买
铝合⾦板 x1购买
摆放位置如图所⽰，可以选择我们的铝基板⻋架作为固定k230和云台的底板，也可以⾃⾏选择能固定的底板，底
盘可以㬵给粘住以免云台动的幅度⼤导致偏移，k230固定在⼆维云台上⾯,⽤电池的时候如果云台转动幅度过⼤可以适
度减⼩pid参数。
```

### 第2页

```
⾸先按照⼆维云台安装教程搭建好⼆维云台
⼆维云台 24路舵机驱动板
X轴舵机 S1
Y轴舵机 S2
K230视觉模块 24路电机驱动板
GND GND
TX RX3
RX TX3
注意:插舵机的线时⼀定要将⻩⾊线对准24路舵机驱动板的⻩⾊GPIO⼝，褐⾊线对准24路舵机驱动板的⿊⾊GPIO
```

### 第3页

```
关键代码解析
5.K230
主程序流程：
初始化PipeLine
创建PipeLine实例
执⾏Demo函数
Demo执⾏流程：
初始化参数（模型路径、阈值等）
初始化⼈体检测类
进⼊主循环处理图像
```


## MSPM0底盘-视觉巡线

**页数:** 9

### 第1页

```
1.开篇说明
本案例使用到的电机驱动板是亚博的四路电机驱动板，如果使用该驱动板，请先阅读四路电机驱动板资
料中的《电机介绍以及用法》，了解清楚自己现使用的电机参数、接线方式、供电电压。以免造成烧坏
主板或者电机的后果。
2.实验准备
轮式小车底盘、4*L520电机、12V锂电池、K230视觉模块、亚博MSPM0G3507核心板。
4个电机接口对应小车的关系如下：
M1 -> 左上电机(小车的左前轮) M3 -> 右上电机(小车的右前轮)
```

### 第2页

```
四路电机驱动板 亚博MSPM0G3507
GND GND
RX2 PB6
TX2 PB7
下面以M1电机为例，其他电机依此类推：
电机 四路电机驱动板(Motor)
M2 M1-
VCC 3V3
```

### 第3页

```
Visual_line_tracking.py中提供红、绿、蓝、黑，四种预设颜色的识别，如果识别效果不好，可以看K230
的颜色识别教程，学习如何将LAB阈值更换为适配自己环境的阈值。
这里可以修改成自己要巡线的颜色：
如果是巡线效果不满意，可以修改ProtocolHub工程中app_motor.c文件的PID值。
！如果选购的是双驱版本的国赛底盘，既需要修改电机的PID，也需要app_motor.c文件中的PID，
这里以双驱L520电机为例，适配了一套可用的PID参数。电机的PID为：P:1.9, I:0.2, D:0.8，巡线的PID为
P:3.5, I:0, D:13。
4.代码解析
```


## MSPM0底盘-人脸追踪

**页数:** 9

### 第1页

```
1.开篇说明
本案例使用到的电机驱动板是亚博的四路电机驱动板，如果使用该驱动板，请先阅读四路电机驱动板资
料中的《电机介绍以及用法》，了解清楚自己现使用的电机参数、接线方式、供电电压。以免造成烧坏
主板或者电机的后果。
2.实验准备
轮式小车底盘、4*L520电机、12V锂电池、K230视觉模块、亚博MSPM0G3507核心板。
4个电机接口对应小车的关系如下：
M1 -> 左上电机(小车的左前轮) M3 -> 右上电机(小车的右前轮)
```

### 第2页

```
四路电机驱动板 亚博MSPM0G3507
GND GND
RX2 PB6
TX2 PB7
下面以M1电机为例，其他电机依此类推：
电机 四路电机驱动板(Motor)
M2 M1-
VCC 3V3
```

### 第3页

```
4.代码解析
main.c
#define MOTOR_TYPE 5 //1:520电机 2:310电机 3:测速码盘TT电机 4:TT直流减速电机 5:L型520
//1:520 motor 2:310 motor 3:speed code disc TT motor 4:TT
DC reduction motor 5:L type 520 motor
//修改当前要运行的颜色案例 Modify the color case currently being run
ColorMode color_mode = 1; //1:巡线、2:跟踪 1: Patrol, 2: Tracking
//选择是否在初始化完成后，小车自主向前走，0为否，1为是(自主避让案例使用)
```


## MSPM0底盘-颜色追踪

**页数:** 9

### 第1页

```
1.开篇说明
本案例使用到的电机驱动板是亚博的四路电机驱动板，如果使用该驱动板，请先阅读四路电机驱动板资
料中的《电机介绍以及用法》，了解清楚自己现使用的电机参数、接线方式、供电电压。以免造成烧坏
主板或者电机的后果。
2.实验准备
轮式小车底盘、4*L520电机、12V锂电池、K230视觉模块、亚博MSPM0G3507核心板。
4个电机接口对应小车的关系如下：
M1 -> 左上电机(小车的左前轮) M3 -> 右上电机(小车的右前轮)
```

### 第2页

```
四路电机驱动板 亚博MSPM0G3507
GND GND
RX2 PB6
TX2 PB7
下面以M1电机为例，其他电机依此类推：
电机 四路电机驱动板(Motor)
M2 M1-
VCC 3V3
```

### 第3页

```
这里可以修改成自己要追踪的颜色：
如果是追踪效果不满意，可以修改ProtocolHub工程中app_motor.c文件的PID值。
4.代码解析
main.c
#define MOTOR_TYPE 5 //1:520电机 2:310电机 3:测速码盘TT电机 4:TT直流减速电机 5:L型520
//1:520 motor 2:310 motor 3:speed code disc TT motor 4:TT
DC reduction motor 5:L type 520 motor
//修改当前要运行的颜色案例 Modify the color case currently being run
```


## MSPM0底盘-目标追踪

**页数:** 9

### 第1页

```
1.开篇说明
本案例使用到的电机驱动板是亚博的四路电机驱动板，如果使用该驱动板，请先阅读四路电机驱动板资
料中的《电机介绍以及用法》，了解清楚自己现使用的电机参数、接线方式、供电电压。以免造成烧坏
主板或者电机的后果。
2.实验准备
轮式小车底盘、4*L520电机、12V锂电池、K230视觉模块、亚博MSPM0G3507核心板。
4个电机接口对应小车的关系如下：
M1 -> 左上电机(小车的左前轮) M3 -> 右上电机(小车的右前轮)
```

### 第2页

```
四路电机驱动板 亚博MSPM0G3507
GND GND
RX2 PB6
TX2 PB7
下面以M1电机为例，其他电机依此类推：
电机 四路电机驱动板(Motor)
M2 M1-
VCC 3V3
```

### 第3页

```
如果对追踪的效果不满意，可以修改ProtocolHub工程中app_motor.c文件的PID值。
4.代码解析
main.c
#define MOTOR_TYPE 5 //1:520电机 2:310电机 3:测速码盘TT电机 4:TT直流减速电机 5:L型520
//1:520 motor 2:310 motor 3:speed code disc TT motor 4:TT
DC reduction motor 5:L type 520 motor
//修改当前要运行的颜色案例 Modify the color case currently being run
ColorMode color_mode = 1; //1:巡线、2:跟踪 1: Patrol, 2: Tracking
```


## MSPM0底盘-自主避让

**页数:** 9

### 第1页

```
1.开篇说明
本案例使用到的电机驱动板是亚博的四路电机驱动板，如果使用该驱动板，请先阅读四路电机驱动板资
料中的《电机介绍以及用法》，了解清楚自己现使用的电机参数、接线方式、供电电压。以免造成烧坏
主板或者电机的后果。
2.实验准备
轮式小车底盘、4*L520电机、12V锂电池、K230视觉模块、亚博MSPM0G3507核心板。
4个电机接口对应小车的关系如下：
M1 -> 左上电机(小车的左前轮) M3 -> 右上电机(小车的右前轮)
```

### 第2页

```
四路电机驱动板 亚博MSPM0G3507
GND GND
RX2 PB6
TX2 PB7
下面以M1电机为例，其他电机依此类推：
电机 四路电机驱动板(Motor)
M2 M1-
VCC 3V3
```

### 第3页

```
#define MOTOR_TYPE 5 //1:520电机 2:310电机 3:测速码盘TT电机 4:TT直流减速电机 5:L型520
//1:520 motor 2:310 motor 3:speed code disc TT motor 4:TT
DC reduction motor 5:L type 520 motor
//修改当前要运行的颜色案例 Modify the color case currently being run
ColorMode color_mode = 1; //1:巡线、2:跟踪 1: Patrol, 2: Tracking
//选择是否在初始化完成后，小车自主向前走，0为否，1为是(自主避让案例使用)
//Select whether the car moves forward autonomously after initialization is
completed, 0 for no, 1 for yes (used in autonomous avoidance cases)
```


## MSPM0底盘-车牌追踪

**页数:** 9

### 第1页

```
1.开篇说明
本案例使用到的电机驱动板是亚博的四路电机驱动板，如果使用该驱动板，请先阅读四路电机驱动板资
料中的《电机介绍以及用法》，了解清楚自己现使用的电机参数、接线方式、供电电压。以免造成烧坏
主板或者电机的后果。
2.实验准备
轮式小车底盘、4*L520电机、12V锂电池、K230视觉模块、亚博MSPM0G3507核心板。
4个电机接口对应小车的关系如下：
M1 -> 左上电机(小车的左前轮) M3 -> 右上电机(小车的右前轮)
```

### 第2页

```
四路电机驱动板 亚博MSPM0G3507
GND GND
RX2 PB6
TX2 PB7
下面以M1电机为例，其他电机依此类推：
电机 四路电机驱动板(Motor)
M2 M1-
VCC 3V3
```

### 第3页

```
4.代码解析
main.c
#define MOTOR_TYPE 5 //1:520电机 2:310电机 3:测速码盘TT电机 4:TT直流减速电机 5:L型520
//1:520 motor 2:310 motor 3:speed code disc TT motor 4:TT
DC reduction motor 5:L type 520 motor
//修改当前要运行的颜色案例 Modify the color case currently being run
ColorMode color_mode = 1; //1:巡线、2:跟踪 1: Patrol, 2: Tracking
//选择是否在初始化完成后，小车自主向前走，0为否，1为是(自主避让案例使用)
```


## MSPM0底盘-路标识别

**页数:** 13

### 第1页

```
1.开篇说明
本案例使用到的电机驱动板是亚博的四路电机驱动板，如果使用该驱动板，请先阅读四路电机驱动板资
料中的《电机介绍以及用法》，了解清楚自己现使用的电机参数、接线方式、供电电压。以免造成烧坏
主板或者电机的后果。
2.实验准备
轮式小车底盘、4*L520电机、12V锂电池、K230视觉模块、亚博MSPM0G3507核心板。
4个电机接口对应小车的关系如下：
M1 -> 左上电机(小车的左前轮) M3 -> 右上电机(小车的右前轮)
```

### 第2页

```
四路电机驱动板 亚博MSPM0G3507
GND GND
RX2 PB6
TX2 PB7
下面以M1电机为例，其他电机依此类推：
电机 四路电机驱动板(Motor)
M2 M1-
VCC 3V3
```

### 第3页

```
//1:520 motor 2:310 motor 3:speed code disc TT motor 4:TT
DC reduction motor 5:L type 520 motor
//修改当前要运行的颜色案例 Modify the color case currently being run
ColorMode color_mode = 1; //1:巡线、2:跟踪 1: Patrol, 2: Tracking
//选择是否在初始化完成后，小车自主向前走，0为否，1为是(自主避让案例使用)
//Select whether the car moves forward autonomously after initialization is
completed, 0 for no, 1 for yes (used in autonomous avoidance cases)
int Car_Auto_Drive = 0;
```


## MSPM0底盘-双驱适配

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\19.拓展案例(另购)\\MSPM0轮式底盘V1V2结合K230应用案例\\双驱适配指南\\双驱适配指南.pdf'


## STM32底盘-人脸追踪

**页数:** 9

### 第1页

```
1.开篇说明
本案例使用到的电机驱动板是亚博的四路电机驱动板，如果使用该驱动板，请先阅读四路电机驱动板资
料中的《电机介绍以及用法》，了解清楚自己现使用的电机参数、接线方式、供电电压。以免造成烧坏
主板或者电机的后果。
2.实验准备
轮式小车底盘、4*L520电机、12V锂电池、K230视觉模块、亚博STM32F103C8T6核心板。
4个电机接口对应小车的关系如下：
M1 -> 左上电机(小车的左前轮) M3 -> 右上电机(小车的右前轮)
```

### 第2页

```
四路电机驱动板 亚博STM32F103C8T6
GND GND
SCL PB10
SDA PB11
下面以M1电机为例，其他电机依此类推：
电机 四路电机驱动板(Motor)
M2 M1-
VCC 3V3
```

### 第3页

```
4.代码解析
main.c
#define MOTOR_TYPE 5 //1:520电机 2:310电机 3:测速码盘TT电机 4:TT直流减速电机 5:L型520
//1:520 motor 2:310 motor 3:speed code disc TT motor 4:TT
DC reduction motor 5:L type 520 motor
//修改当前要运行的颜色案例 Modify the color case currently being run
ColorMode color_mode = 1; //1:巡线、2:跟踪 1: Patrol, 2: Tracking
//选择是否在初始化完成后，小车自主向前走，0为否，1为是(自主避让案例使用)
```


## STM32底盘-颜色追踪

**页数:** 9

### 第1页

```
1.开篇说明
本案例使用到的电机驱动板是亚博的四路电机驱动板，如果使用该驱动板，请先阅读四路电机驱动板资
料中的《电机介绍以及用法》，了解清楚自己现使用的电机参数、接线方式、供电电压。以免造成烧坏
主板或者电机的后果。
2.实验准备
轮式小车底盘、4*L520电机、12V锂电池、K230视觉模块、亚博STM32F103C8T6核心板。
4个电机接口对应小车的关系如下：
M1 -> 左上电机(小车的左前轮) M3 -> 右上电机(小车的右前轮)
```

### 第2页

```
四路电机驱动板 亚博STM32F103C8T6
GND GND
SCL PB10
SDA PB11
下面以M1电机为例，其他电机依此类推：
电机 四路电机驱动板(Motor)
M2 M1-
VCC 3V3
```

### 第3页

```
这里可以修改成自己要追踪的颜色：
如果是追踪效果不满意，可以修改ProtocolHub工程中app_motor.c文件的PID值。
4.代码解析
main.c
#define MOTOR_TYPE 5 //1:520电机 2:310电机 3:测速码盘TT电机 4:TT直流减速电机 5:L型520
//1:520 motor 2:310 motor 3:speed code disc TT motor 4:TT
DC reduction motor 5:L type 520 motor
//修改当前要运行的颜色案例 Modify the color case currently being run
```


## STM32底盘-目标追踪

**页数:** 8

### 第1页

```
1.开篇说明
本案例使用到的电机驱动板是亚博的四路电机驱动板，如果使用该驱动板，请先阅读四路电机驱动板资
料中的《电机介绍以及用法》，了解清楚自己现使用的电机参数、接线方式、供电电压。以免造成烧坏
主板或者电机的后果。
2.实验准备
轮式小车底盘、4*L520电机、12V锂电池、K230视觉模块、亚博STM32F103C8T6核心板。
4个电机接口对应小车的关系如下：
M1 -> 左上电机(小车的左前轮) M3 -> 右上电机(小车的右前轮)
```

### 第2页

```
四路电机驱动板 亚博STM32F103C8T6
GND GND
SCL PB10
SDA PB11
下面以M1电机为例，其他电机依此类推：
电机 四路电机驱动板(Motor)
M2 M1-
VCC 3V3
```

### 第3页

```
如果对追踪的效果不满意，可以修改ProtocolHub工程中app_motor.c文件的PID值。
4.代码解析
main.c
#define MOTOR_TYPE 5 //1:520电机 2:310电机 3:测速码盘TT电机 4:TT直流减速电机 5:L型520
//1:520 motor 2:310 motor 3:speed code disc TT motor 4:TT
DC reduction motor 5:L type 520 motor
//修改当前要运行的颜色案例 Modify the color case currently being run
ColorMode color_mode = 1; //1:巡线、2:跟踪 1: Patrol, 2: Tracking
```


## STM32底盘-视觉巡线

**页数:** 9

### 第1页

```
1.开篇说明
本案例使用到的电机驱动板是亚博的四路电机驱动板，如果使用该驱动板，请先阅读四路电机驱动板资
料中的《电机介绍以及用法》，了解清楚自己现使用的电机参数、接线方式、供电电压。以免造成烧坏
主板或者电机的后果。
2.实验准备
轮式小车底盘、4*L520电机、12V锂电池、K230视觉模块、亚博STM32F103C8T6核心板。
4个电机接口对应小车的关系如下：
M1 -> 左上电机(小车的左前轮) M3 -> 右上电机(小车的右前轮)
```

### 第2页

```
四路电机驱动板 亚博STM32F103C8T6
GND GND
SCL PB10
SDA PB11
下面以M1电机为例，其他电机依此类推：
电机 四路电机驱动板(Motor)
M2 M1-
VCC 3V3
```

### 第3页

```
Visual_line_tracking.py中提供红、绿、蓝、黑，四种预设颜色的识别，如果识别效果不好，可以看K230
的颜色识别教程，学习如何将LAB阈值更换为适配自己环境的阈值。
这里可以修改成自己要巡线的颜色：
如果是巡线效果不满意，可以修改ProtocolHub工程中app_motor.c文件的PID值。
！如果选购的是双驱版本的国赛底盘，既需要修改电机的PID，也需要app_motor.c文件中的PID，
这里以双驱L520电机为例，适配了一套可用的PID参数。电机的PID为：P:1.9, I:0.2, D:0.8，巡线的PID为
P:3.5, I:0, D:13。
4.代码解析
```


## STM32底盘-自主避让

**页数:** 9

### 第1页

```
1.开篇说明
本案例使用到的电机驱动板是亚博的四路电机驱动板，如果使用该驱动板，请先阅读四路电机驱动板资
料中的《电机介绍以及用法》，了解清楚自己现使用的电机参数、接线方式、供电电压。以免造成烧坏
主板或者电机的后果。
2.实验准备
轮式小车底盘、4*L520电机、12V锂电池、K230视觉模块、亚博STM32F103C8T6核心板。
4个电机接口对应小车的关系如下：
M1 -> 左上电机(小车的左前轮) M3 -> 右上电机(小车的右前轮)
```

### 第2页

```
四路电机驱动板 亚博STM32F103C8T6
GND GND
SCL PB10
SDA PB11
下面以M1电机为例，其他电机依此类推：
电机 四路电机驱动板(Motor)
M2 M1-
VCC 3V3
```

### 第3页

```
#define MOTOR_TYPE 5 //1:520电机 2:310电机 3:测速码盘TT电机 4:TT直流减速电机 5:L型520
//1:520 motor 2:310 motor 3:speed code disc TT motor 4:TT
DC reduction motor 5:L type 520 motor
//修改当前要运行的颜色案例 Modify the color case currently being run
ColorMode color_mode = 1; //1:巡线、2:跟踪 1: Patrol, 2: Tracking
//选择是否在初始化完成后，小车自主向前走，0为否，1为是(自主避让案例使用)
//Select whether the car moves forward autonomously after initialization is
c
```


## STM32底盘-路标识别

**页数:** 12

### 第1页

```
1.开篇说明
本案例使用到的电机驱动板是亚博的四路电机驱动板，如果使用该驱动板，请先阅读四路电机驱动板资
料中的《电机介绍以及用法》，了解清楚自己现使用的电机参数、接线方式、供电电压。以免造成烧坏
主板或者电机的后果。
2.实验准备
轮式小车底盘、4*L520电机、12V锂电池、K230视觉模块、亚博STM32F103C8T6核心板。
4个电机接口对应小车的关系如下：
M1 -> 左上电机(小车的左前轮) M3 -> 右上电机(小车的右前轮)
```

### 第2页

```
四路电机驱动板 亚博STM32F103C8T6
GND GND
SCL PB10
SDA PB11
下面以M1电机为例，其他电机依此类推：
电机 四路电机驱动板(Motor)
M2 M1-
VCC 3V3
```

### 第3页

```
//1:520 motor 2:310 motor 3:speed code disc TT motor 4:TT
DC reduction motor 5:L type 520 motor
//修改当前要运行的颜色案例 Modify the color case currently being run
ColorMode color_mode = 1; //1:巡线、2:跟踪 1: Patrol, 2: Tracking
//选择是否在初始化完成后，小车自主向前走，0为否，1为是(自主避让案例使用)
//Select whether the car moves forward autonomously after initialization is
completed, 0 for no, 1 for yes (used in autonomous avoidance cases)
in
```


## STM32底盘-车牌追踪

**页数:** 9

### 第1页

```
1.开篇说明
本案例使用到的电机驱动板是亚博的四路电机驱动板，如果使用该驱动板，请先阅读四路电机驱动板资
料中的《电机介绍以及用法》，了解清楚自己现使用的电机参数、接线方式、供电电压。以免造成烧坏
主板或者电机的后果。
2.实验准备
轮式小车底盘、4*L520电机、12V锂电池、K230视觉模块、亚博STM32F103C8T6核心板。
4个电机接口对应小车的关系如下：
M1 -> 左上电机(小车的左前轮) M3 -> 右上电机(小车的右前轮)
```

### 第2页

```
四路电机驱动板 亚博STM32F103C8T6
GND GND
SCL PB10
SDA PB11
下面以M1电机为例，其他电机依此类推：
电机 四路电机驱动板(Motor)
M2 M1-
VCC 3V3
```

### 第3页

```
4.代码解析
main.c
#define MOTOR_TYPE 5 //1:520电机 2:310电机 3:测速码盘TT电机 4:TT直流减速电机 5:L型520
//1:520 motor 2:310 motor 3:speed code disc TT motor 4:TT
DC reduction motor 5:L type 520 motor
//修改当前要运行的颜色案例 Modify the color case currently being run
ColorMode color_mode = 1; //1:巡线、2:跟踪 1: Patrol, 2: Tracking
//选择是否在初始化完成后，小车自主向前走，0为否，1为是(自主避让案例使用)
```


## STM32底盘-人体跟随

**页数:** 9

### 第1页

```
1.开篇说明
本案例使用到的电机驱动板是亚博的四路电机驱动板，如果使用该驱动板，请先阅读四路电机驱动板资
料中的《电机介绍以及用法》，了解清楚自己现使用的电机参数、接线方式、供电电压。以免造成烧坏
主板或者电机的后果。
2.实验准备
轮式小车底盘、4*L520电机、12V锂电池、K230视觉模块、亚博STM32F103C8T6核心板。
4个电机接口对应小车的关系如下：
M1 -> 左上电机(小车的左前轮) M3 -> 右上电机(小车的右前轮)
```

### 第2页

```
四路电机驱动板 亚博STM32F103C8T6
GND GND
SCL PB10
SDA PB11
下面以M1电机为例，其他电机依此类推：
电机 四路电机驱动板(Motor)
M2 M1-
VCC 3V3
```

### 第3页

```
4.代码解析
main.c
#define MOTOR_TYPE 5 //1:520电机 2:310电机 3:测速码盘TT电机 4:TT直流减速电机 5:L型520
//1:520 motor 2:310 motor 3:speed code disc TT motor 4:TT
DC reduction motor 5:L type 520 motor
//修改当前要运行的颜色案例 Modify the color case currently being run
ColorMode color_mode = 1; //1:巡线、2:跟踪 1: Patrol, 2: Tracking
//选择是否在初始化完成后，小车自主向前走，0为否，1为是(自主避让案例使用)
```


## STM32底盘-OCR

**页数:** 9

### 第1页

```
OCR字符识别动作
1.开篇说明
本案例使用到的电机驱动板是亚博的四路电机驱动板，如果使用该驱动板，请先阅读四路电机驱动板资
料中的《电机介绍以及用法》，了解清楚自己现使用的电机参数、接线方式、供电电压。以免造成烧坏
主板或者电机的后果。
2.实验准备
轮式小车底盘、4*L520电机、12V锂电池、K230视觉模块、亚博STM32F103C8T6核心板。
4个电机接口对应小车的关系如下：
```

### 第2页

```
四路电机驱动板 亚博STM32F103C8T6
GND GND
SCL PB10
SDA PB11
下面以M1电机为例，其他电机依此类推：
电机 四路电机驱动板(Motor)
M2 M1-
VCC 3V3
```

### 第3页

```
4.代码解析
main.c
#define MOTOR_TYPE 5 //1:520电机 2:310电机 3:测速码盘TT电机 4:TT直流减速电机 5:L型520
//1:520 motor 2:310 motor 3:speed code disc TT motor 4:TT
DC reduction motor 5:L type 520 motor
//修改当前要运行的颜色案例 Modify the color case currently being run
ColorMode color_mode = 1; //1:巡线、2:跟踪 1: Patrol, 2: Tracking
//选择是否在初始化完成后，小车自主向前走，0为否，1为是(自主避让案例使用)
```


## STM32底盘-二维码

**页数:** 9

### 第1页

```
二维码识别动作
1.开篇说明
本案例使用到的电机驱动板是亚博的四路电机驱动板，如果使用该驱动板，请先阅读四路电机驱动板资
料中的《电机介绍以及用法》，了解清楚自己现使用的电机参数、接线方式、供电电压。以免造成烧坏
主板或者电机的后果。
2.实验准备
轮式小车底盘、4*L520电机、12V锂电池、K230视觉模块、亚博STM32F103C8T6核心板。
4个电机接口对应小车的关系如下：
```

### 第2页

```
四路电机驱动板 亚博STM32F103C8T6
GND GND
SCL PB10
SDA PB11
下面以M1电机为例，其他电机依此类推：
电机 四路电机驱动板(Motor)
M2 M1-
VCC 3V3
```

### 第3页

```
4.代码解析
main.c
#define MOTOR_TYPE 5 //1:520电机 2:310电机 3:测速码盘TT电机 4:TT直流减速电机 5:L型520
//1:520 motor 2:310 motor 3:speed code disc TT motor 4:TT
DC reduction motor 5:L type 520 motor
//修改当前要运行的颜色案例 Modify the color case currently being run
ColorMode color_mode = 1; //1:巡线、2:跟踪 1: Patrol, 2: Tracking
//选择是否在初始化完成后，小车自主向前走，0为否，1为是(自主避让案例使用)
```


## STM32底盘-手掌追踪

**页数:** 9

### 第1页

```
1.开篇说明
本案例使用到的电机驱动板是亚博的四路电机驱动板，如果使用该驱动板，请先阅读四路电机驱动板资
料中的《电机介绍以及用法》，了解清楚自己现使用的电机参数、接线方式、供电电压。以免造成烧坏
主板或者电机的后果。
2.实验准备
轮式小车底盘、4*L520电机、12V锂电池、K230视觉模块、亚博STM32F103C8T6核心板。
4个电机接口对应小车的关系如下：
M1 -> 左上电机(小车的左前轮) M3 -> 右上电机(小车的右前轮)
```

### 第2页

```
四路电机驱动板 亚博STM32F103C8T6
GND GND
SCL PB10
SDA PB11
下面以M1电机为例，其他电机依此类推：
电机 四路电机驱动板(Motor)
M2 M1-
VCC 3V3
```

### 第3页

```
4.代码解析
main.c
#define MOTOR_TYPE 5 //1:520电机 2:310电机 3:测速码盘TT电机 4:TT直流减速电机 5:L型520
//1:520 motor 2:310 motor 3:speed code disc TT motor 4:TT
DC reduction motor 5:L type 520 motor
//修改当前要运行的颜色案例 Modify the color case currently being run
ColorMode color_mode = 1; //1:巡线、2:跟踪 1: Patrol, 2: Tracking
//选择是否在初始化完成后，小车自主向前走，0为否，1为是(自主避让案例使用)
```


## STM32底盘-颜色反应

**页数:** 6

### 第1页

```
1.开篇说明
本案例使用的是亚博14灯珠 RGB灯条模块，没有使用到电机，RGB灯条不在套餐内，需要自行另外购
2.实验准备
K230视觉模块、亚博STM32F103C8T6核心板、14灯珠 RGB灯条。
14灯珠 RGB灯条 亚博STM32F103C8T6
GND GND
LED PA7
```

### 第2页

```
K230 亚博STM32F103C8T6
GND GND
TXD PA3
RXD PA2
3.实验操作
1.按照教程的硬件接线说明进行接线。
2.给STM32烧录ProtocolHub工程
3.将Color_Reaction.py放置于K230的sdcard根目录下，并重命名为main.py，然后reset或者重新上电。
```

### 第3页

```
//硬件初始化 Hardware Initialization
BSP_init();
Set_Motor(MOTOR_TYPE);
if(Car_Auto_Drive)//K230上电初始化需要时间，等待初始化完成之后再开始前进。 It takes
time for K230 to power on and initialize. Wait until the initialization is
complete before moving forward.
delay_ms(1000);delay_ms(1000);delay_ms(1000);delay_ms(1000);delay_ms(1000);delay_
ms(1000);delay_ms(1000);delay_ms(1000);delay_ms(1000);delay_ms(1000);
```


## STM32底盘-机器码追踪

**页数:** 9

### 第1页

```
1.开篇说明
本案例使用到的电机驱动板是亚博的四路电机驱动板，如果使用该驱动板，请先阅读四路电机驱动板资
料中的《电机介绍以及用法》，了解清楚自己现使用的电机参数、接线方式、供电电压。以免造成烧坏
主板或者电机的后果。
2.实验准备
轮式小车底盘、4*L520电机、12V锂电池、K230视觉模块、亚博STM32F103C8T6核心板。
4个电机接口对应小车的关系如下：
M1 -> 左上电机(小车的左前轮) M3 -> 右上电机(小车的右前轮)
```

### 第2页

```
四路电机驱动板 亚博STM32F103C8T6
GND GND
SCL PB10
SDA PB11
下面以M1电机为例，其他电机依此类推：
电机 四路电机驱动板(Motor)
M2 M1-
VCC 3V3
```

### 第3页

```
4.代码解析
main.c
#define MOTOR_TYPE 5 //1:520电机 2:310电机 3:测速码盘TT电机 4:TT直流减速电机 5:L型520
//1:520 motor 2:310 motor 3:speed code disc TT motor 4:TT
DC reduction motor 5:L type 520 motor
//修改当前要运行的颜色案例 Modify the color case currently being run
ColorMode color_mode = 1; //1:巡线、2:跟踪 1: Patrol, 2: Tracking
//选择是否在初始化完成后，小车自主向前走，0为否，1为是(自主避让案例使用)
```


## STM32底盘-注视方向

**页数:** 9

### 第1页

```
注视方向跟随
1.开篇说明
本案例使用到的电机驱动板是亚博的四路电机驱动板，如果使用该驱动板，请先阅读四路电机驱动板资
料中的《电机介绍以及用法》，了解清楚自己现使用的电机参数、接线方式、供电电压。以免造成烧坏
主板或者电机的后果。
2.实验准备
轮式小车底盘、4*L520电机、12V锂电池、K230视觉模块、亚博STM32F103C8T6核心板。
4个电机接口对应小车的关系如下：
```

### 第2页

```
四路电机驱动板 亚博STM32F103C8T6
GND GND
SCL PB10
SDA PB11
下面以M1电机为例，其他电机依此类推：
电机 四路电机驱动板(Motor)
M2 M1-
VCC 3V3
```

### 第3页

```
//1:520 motor 2:310 motor 3:speed code disc TT motor 4:TT
DC reduction motor 5:L type 520 motor
//修改当前要运行的颜色案例 Modify the color case currently being run
ColorMode color_mode = 1; //1:巡线、2:跟踪 1: Patrol, 2: Tracking
//选择是否在初始化完成后，小车自主向前走，0为否，1为是(自主避让案例使用)
//Select whether the car moves forward autonomously after initialization is
completed, 0 for no, 1 for yes (used in autonomous avoidance cases)
in
```



# K230 - LVGL + 绘制 + 图形检测 + AI字符识别 PDF 总结


## LVGL

**页数:** 995

### 第1页

```
LVGL Documentation 8.3
LVGL community
May 06, 2024
```

### 第2页

```
CONTENTS
1 Introduction 2
1.1 Keyfeatures . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 2
1.2 Requirements . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
1.3 License . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
1.4 Repositorylayout . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
1.5 Releasepolicy. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
1.6 FAQ . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4
2 Examples 8
2.1 Getstarted . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8
2.2 Styles . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 13
2.3 Animations . . . . . . . . . . . . . . . . . . . . 
```

### 第3页

```
5.6 Layers. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 378
5.7 Events. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 380
5.8 Inputdevices . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 388
5.9 Displays . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 398
5.10 Colors . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 404
5.11 Fonts . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 413
5.12 Images . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 420
5.13 Filesystem . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 433
5.14 Animations . . . . . . . . . . . . . . . . . . . . . . . . . . .
```

### 第4页

```
11.5 v8.3.73May2023 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 902
11.6 v8.3.63April2023 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 903
11.7 v8.3.57February2023 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 904
11.8 v8.3.415December2022 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 904
11.9 v8.3.306October2022 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 905
11.10 v8.3.227September2022 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 905
11.11 v8.3.125July2022 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 906
11.12 v8.3.06July2022 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 907
11.13 v8.2.031January2022 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
```

### 第5页

```
LVGLDocumentation8.3
PDFversion: LVGL.pdf
CONTENTS 1
```

### 第6页

```
CHAPTER
INTRODUCTION
LVGL(LightandVersatileGraphicsLibrary)isafreeandopen-sourcegraphicslibraryprovidingeverythingyouneed
tocreateanembeddedGUIwitheasy-to-usegraphicalelements,beautifulvisualeffectsandalowmemoryfootprint.
1.1 Key features
• Powerfulbuildingblockssuchasbuttons,charts,lists,sliders,images,etc.
• Advancedgraphicswithanimations,anti-aliasing,opacity,smoothscrolling
• Variousinputdevicessuchastouchpad,mouse,keyboard,encoder,etc.
• Multi-languagesupportwithUTF-8encoding
• Multi-displaysupport,i.e. usemultipleTFT,monochromedisplayssimultaneously
• FullycustomizablegraphicelementswithCSS-likestyles
• Hardwareindependent: usewithanymicrocontrollerordisplay
• Scalable: abletooperatewithlittlememory(64kBFlash,16kBRAM)
• OS,externalmemoryandGPUaresupportedbutnotrequired
• Singleframebufferoperationevenwithadvancedgraphiceffects
```


## 绘制圆形

**页数:** 3

### 第1页

```
API 文档
draw_circle
例程运行效果
本节我们介绍绘制线条的draw_circle()方法
API 文档
draw_circle
image.draw_circle(x, y, radius[, color[, thickness=1[, fill=False]]])
在图像上绘制一个圆形。参数可以分别传入 x, y, radius，也可以作为元组 (x, y, radius) 一起
color: 表示颜色的 RGB888 元组，适用于灰度或 RGB565 图像，默认为白色。对于灰度图像，还
可以传递像素值（范围 0-255）；对于 RGB565 图像，可以传递字节翻转的 RGB565 值。
thickness: 控制圆形边框的像素宽度，默认为 1。
fill: 设置为 True 时，将填充圆形内部，默认为 False。
该方法返回图像对象，允许通过链式调用其他方法。
# Import required modules
# 导入所需的模块
```

### 第2页

```
# Create main background image with white color
# 创建白色背景的主图像
img = image.Image(DISPLAY_WIDTH, DISPLAY_HEIGHT, image.ARGB8888)
img.clear()
img.draw_rectangle(0, 0, DISPLAY_WIDTH, DISPLAY_HEIGHT,color=
(255,255,255),fill=True)
# Initialize display with ST7701 driver
# 使用ST7701驱动初始化显示器
Display.init(Display.ST7701, width = DISPLAY_WIDTH, height = DISPLAY_HEIGHT,
to_ide = True)
# Initialize media manager
# 初始化媒体管理器
MediaManager.init()
img.draw_circle(320, 240, 150, color=(50, 50, 50), thickness=8) # 外圈
img.draw_circle(320, 240, 130, color=(80, 80, 80), thickness=5) # 内圈
```

### 第3页

```
# Cleanup and deinitialize display
# 清理并反初始化显示器
Display.deinit()
os.exitpoint(os.EXITPOINT_ENABLE_SLEEP)
time.sleep_ms(100)
# Release media resources
# 释放媒体资源
MediaManager.deinit()
if __name__ == "__main__":
# Enable exit points and run display test
# 启用退出点并运行显示测试
os.exitpoint(os.EXITPOINT_ENABLE)
display_test()
例程运行效果
可以看到，我们在屏幕的中心用圆形绘制了一个类似于“机械轴承”或者“车轮”的图形
```


## 绘制矩形

**页数:** 3

### 第1页

```
API 文档
draw_rectangle
例程运行效果
本节我们介绍绘制线条的draw_rectangle()方法
API 文档
draw_rectangle
image.draw_rectangle(x, y, w, h[, color[, thickness=1[, fill=False]]])
在图像上绘制一个矩形。可以分别传入参数 x, y, w, h，也可以作为元组 (x, y, w, h) 一起传
color: 表示颜色的 RGB888 元组，适用于灰度或 RGB565 图像，默认为白色。对于灰度图像，还
可以传递像素值（范围 0-255）；对于 RGB565 图像，可以传递字节翻转的 RGB565 值。
thickness: 控制矩形边框的像素宽度，默认为 1。
fill: 设置为 True 时，将填充矩形内部，默认为 False。
该方法返回图像对象，允许通过链式调用其他方法。
不支持压缩图像和 Bayer 格式图像。
# Import required modules
```

### 第2页

```
# Create main background image with white color
# 创建白色背景的主图像
img = image.Image(DISPLAY_WIDTH, DISPLAY_HEIGHT, image.ARGB8888)
img.clear()
img.draw_rectangle(0, 0, DISPLAY_WIDTH, DISPLAY_HEIGHT,color=
(255,255,255),fill=True)
# Initialize display with ST7701 driver
# 使用ST7701驱动初始化显示器
Display.init(Display.ST7701, width = DISPLAY_WIDTH, height = DISPLAY_HEIGHT,
to_ide = True)
# Initialize media manager
# 初始化媒体管理器
MediaManager.init()
# 主要的装饰性矩形图案 - 居中调整
# 使用不同深浅的天蓝色营造层次感
```

### 第3页

```
except BaseException as e:
print(f"Exception {e}")
# Cleanup and deinitialize display
# 清理并反初始化显示器
Display.deinit()
os.exitpoint(os.EXITPOINT_ENABLE_SLEEP)
time.sleep_ms(100)
# Release media resources
# 释放媒体资源
MediaManager.deinit()
if __name__ == "__main__":
# Enable exit points and run display test
# 启用退出点并运行显示测试
os.exitpoint(os.EXITPOINT_ENABLE)
display_test()
```


## 绘制椭圆

**页数:** 3

### 第1页

```
例程运行效果
本节我们介绍绘制椭圆的draw_ellipse()方法
draw_ellipse函数可实现在图像上绘制一个椭圆。
image.draw_ellipse(cx, cy, rx, ry, color, thickness=1)
cx, cy：椭圆中心的坐标。
rx, ry：椭圆的半径（x轴和y轴方向）。
color：椭圆的颜色。
thickness：椭圆边框的厚度（默认为1）。
详情请参考OpenMV的官方文档
# Import required modules
# 导入所需的模块
import time, os, urandom, sys, math
# Import display and media related modules
# 导入显示和媒体相关模块
from media.display import *
```

### 第2页

```
img.clear()
img.draw_rectangle(0, 0, DISPLAY_WIDTH, DISPLAY_HEIGHT,color=
(255,255,255),fill=True)
# Initialize display with ST7701 driver
# 使用ST7701驱动初始化显示器
Display.init(Display.ST7701, width = DISPLAY_WIDTH, height = DISPLAY_HEIGHT,
to_ide = True)
# Initialize media manager
# 初始化媒体管理器
MediaManager.init()
for i in range(10):
x = randint(0, 2 * img.width()) - img.width() // 2
y = randint(0, 2 * img.height()) - img.height() // 2
rx = randint(0, max(img.height(), img.width()) // 2)
ry = randint(0, max(img.height(), img.width()) // 2)
```


## 绘制箭头

**页数:** 3

### 第1页

```
API 文档
例程运行效果
本节我们介绍绘制线条的draw_arrow()方法
API 文档
image.draw_arrow(x0, y0, x1, y1[, color[, thickness=1]])
在图像上绘制从 (x0, y0) 到 (x1, y1) 的箭头。参数可以分别传入 x0, y0, x1, y1，也可以作为
元组 (x0, y0, x1, y1) 一起传递。
color: 表示颜色的 RGB888 元组，适用于灰度或 RGB565 图像，默认为白色。对于灰度图像，还
可以传递像素值（范围 0-255）；对于 RGB565 图像，可以传递字节翻转的 RGB565 值。
thickness: 控制箭头线条的像素宽度，默认为 1。
该方法返回图像对象，允许通过链式调用其他方法。
不支持压缩图像和 Bayer 格式图像。
# Import required modules
# 导入所需的模块
import time, os, urandom, sys, math
```

### 第2页

```
# 创建白色背景的主图像
img = image.Image(DISPLAY_WIDTH, DISPLAY_HEIGHT, image.ARGB8888)
img.clear()
img.draw_rectangle(0, 0, DISPLAY_WIDTH, DISPLAY_HEIGHT,color=
(255,255,255),fill=True)
# Initialize display with ST7701 driver
# 使用ST7701驱动初始化显示器
Display.init(Display.ST7701, width = DISPLAY_WIDTH, height = DISPLAY_HEIGHT,
to_ide = True)
# Initialize media manager
# 初始化媒体管理器
MediaManager.init()
# 中央主要箭头，象征前进方向
img.draw_arrow(320, 200, 400, 200, color=(0, 191, 255), thickness=5) #
# 辅助箭头，增加层次感
```

### 第3页

```
except BaseException as e:
print(f"Exception {e}")
# Cleanup and deinitialize display
# 清理并反初始化显示器
Display.deinit()
os.exitpoint(os.EXITPOINT_ENABLE_SLEEP)
time.sleep_ms(100)
# Release media resources
# 释放媒体资源
MediaManager.deinit()
if __name__ == "__main__":
# Enable exit points and run display test
# 启用退出点并运行显示测试
os.exitpoint(os.EXITPOINT_ENABLE)
display_test()
```


## 绘制十字准心

**页数:** 3

### 第1页

```
绘制十字准心
绘制十字准心
API 文档
例程运行效果
本节我们介绍绘制十字准心的draw_cross()方法
API 文档
image.draw_cross(x, y[, color[, size=5[, thickness=1]]])
在图像上绘制一个十字标记。参数可以分别传入 x, y，也可以作为元组 (x, y) 一起传递。
color: 表示颜色的 RGB888 元组，适用于灰度或 RGB565 图像，默认为白色。对于灰度图像，还
可以传递像素值（范围 0-255）；对于 RGB565 图像，可以传递字节翻转的 RGB565 值。
size: 控制十字标记的大小，默认为 5。
thickness: 控制十字线条的像素宽度，默认为 1。
该方法返回图像对象，允许通过链式调用其他方法。
不支持压缩图像和 Bayer 格式图像。
# Import required modules
```

### 第2页

```
img = image.Image(DISPLAY_WIDTH, DISPLAY_HEIGHT, image.ARGB8888)
img.clear()
img.draw_rectangle(0, 0, DISPLAY_WIDTH, DISPLAY_HEIGHT,color=
(255,255,255),fill=True)
# Initialize display with ST7701 driver
# 使用ST7701驱动初始化显示器
Display.init(Display.ST7701, width = DISPLAY_WIDTH, height = DISPLAY_HEIGHT,
to_ide = True)
# Initialize media manager
# 初始化媒体管理器
MediaManager.init()
# 中心大十字 - 坐标调整为居中
img.draw_cross(320, 240, color=(0, 191, 255), size=40, thickness=3)
# 内圈小十字环绕 - 坐标调整为居中
for i in range(8):
```

### 第3页

```
MediaManager.deinit()
if __name__ == "__main__":
# Enable exit points and run display test
# 启用退出点并运行显示测试
os.exitpoint(os.EXITPOINT_ENABLE)
display_test()
例程运行效果
可以看到，我们在屏幕的中心使用不同大小和不同色调的十字准心来构建一个放射状绘制了一个图形
```


## 绘制文字

**页数:** 3

### 第1页

```
API 文档
draw_string_advanced
draw_string
例程运行效果
本节我们介绍绘制文字的draw_string_advanced方法
API 文档
【推荐使用】
draw_string_advanced
增强版 draw_string，支持中文显示，并允许用户通过 font 参数自定义字体。
image.draw_string_advanced(x, y, char_size, str, [color, font])
【不推荐使用】
draw_string
image.draw_string(x, y, text[, color[, scale=1[, x_spacing=0[, y_spacing=0[,
mono_space=True]]]]])
从图像的 (x, y) 位置开始绘制 8x10 大小的文本。参数可以分别传入 x, y，也可以作为元组 (x,
```

### 第2页

```
# Import required modules
# 导入所需的模块
import time, os, urandom, sys, math
# Import display and media related modules
# 导入显示和媒体相关模块
from media.display import *
from media.media import *
# Define display resolution constants
# 定义显示分辨率常量
DISPLAY_WIDTH = 640
DISPLAY_HEIGHT = 480
def display_test():
Function to test display functionality
测试显示功能的函数
# Create main background image with white color
```

### 第3页

```
# 释放媒体资源
MediaManager.deinit()
if __name__ == "__main__":
# Enable exit points and run display test
# 启用退出点并运行显示测试
os.exitpoint(os.EXITPOINT_ENABLE)
display_test()
例程运行效果
可以看到，我们在屏幕的中心用直线绘制了一个“Hello World”和“你好，世界！”的字符串
```


## 绘制关键点

**页数:** 5

### 第1页

```
什么是关键点？
API 文档
例程运行效果
本节我们介绍绘制关键点的draw_keypoints方法
代码位于 [源码汇总 / 03.Drawing / 07.keypoints_drawing.py]
什么是关键点？
这里的关键点（keypoints）是指图像中的特征点，通常是图像中比较显著或者独特的点，具体来说：
特征点的特性：
这些点通常是图像中的角点、边缘交叉点等具有显著特征的位置
它们在图像的不同视角下都容易被识别
这些点的周围像素值变化较大，使其具有独特性
实际应用中的关键点可能是：
纹理丰富区域的特征点
图案中的显著交叉点
物体轮廓上的重要点
```

### 第2页

```
roi 是感兴趣区域的矩形元组 (x, y, w, h)。若未指定，默认 ROI 为整个图像。操作范围仅限
于该区域内的像素。
threshold 控制提取关键点的数量（取值范围为 0-255）。对于默认的 AGAST 角点检测器，该值
应设为约 20；对于 FAST 角点检测器，该值应设为约 60 至 80。阈值越低，提取的角点越多。
normalized 是布尔值。若为 True，则在多分辨率下关闭关键点提取。若您不关心处理扩展问
题，且希望算法运行更快，则将其设置为 True。
scale_factor 是一个大于 1.0 的浮点数。较高的比例因子运行速度较快，但图像匹配效果相对较
差。理想值介于 1.35 和 1.5 之间。
max_keypoints 是关键点对象能够容纳的最大关键点数量。若关键点对象过大导致内存问题，请
适当降低该值。
corner_detector 是提取关键点所使用的角点检测器算法。可选值为 image.CORNER_FAST 或
image.CORNER_AGAST。FAST 角点检测器速度较快，但准确度较低。
注意： 此方法仅支持灰度图像。
image.draw_keypoints(keypoints[, color[, size=10[, thickness=1[, fill=False]]]])
在图像上绘制特征点。
```

### 第3页

```
# Configure channel 1 output format to 640x480 RGB565
# 配置通道1输出格式为640x480 RGB565
sensor.set_framesize(width=640, height=480, chn=CAM_CHN_ID_1)
sensor.set_pixformat(Sensor.RGB565, chn=CAM_CHN_ID_1)
sensor.set_framesize(width=640, height=480, chn=CAM_CHN_ID_0)
sensor.set_pixformat(Sensor.GRAYSCALE, chn=CAM_CHN_ID_0)
return sensor
def main():
Main function to run camera preview
运行摄像头预览的主函数
sensor = None
roi = (220, 140, 200, 200) # 从(110,70)开始，宽高都是100像素
# Initialize camera sensor
# 初始化摄像头传感器
sensor = init_sensor()
```

### 第4页

```
size=8, # 特征点大小
thickness=4, # 线条粗细
fill=True # 填充特征点
# Display captured frame
# 显示捕获的帧
Display.show_image(img)
except KeyboardInterrupt:
print("User interrupted the program")
print("用户中断了程序")
except Exception as e:
print(f"An error occurred: {str(e)}")
print(f"发生错误: {str(e)}")
finally:
# Cleanup section
# 清理部分
```


## 圆形检测

**页数:** 5

### 第1页

```
例程实验效果简介
圆形检测函数
find_rects
例程实验效果简介
本节例程代码位于：【源码汇总 / 04.Detecting / 03.find_circles.py】
我们用CanMV IDE打开例程代码，将K230用usb连接到电脑上
点击CanMV IDE左下角的运行按钮，
将K230的摄像头对准线段
可以看到屏幕上会标记出画面中的圆形（如果没有屏幕就看帧缓冲区）
【K230识别结果】
```

### 第2页

```
本节我们要用的的外设主要是摄像头模块
线段检测由 K230中的 find_circles() 方法实现，该方法属于image模块
import time, os, sys
from media.sensor import *
from media.display import *
from media.media import *
# 设置图像捕获分辨率 / Set picture capture resolution
PICTURE_WIDTH = 400
PICTURE_HEIGHT = 240
# 显示模式："VIRT"用于无屏幕情况，"LCD"用于有屏幕情况
# Display mode: "VIRT" for virtual display, "LCD" for physical screen
DISPLAY_MODE = "LCD"
# 根据显示模式设置显示分辨率 / Set display resolution based on mode
if DISPLAY_MODE == "VIRT":
# 虚拟显示器模式(1920x1080) / Virtual display mode
```

### 第3页

```
def init_sensor():
"""初始化传感器 / Initialize sensor"""
sensor = Sensor(id=2)
sensor.reset()
sensor.set_framesize(width=PICTURE_WIDTH, height=PICTURE_HEIGHT,
chn=CAM_CHN_ID_0)
sensor.set_pixformat(Sensor.RGB565, chn=CAM_CHN_ID_0)
return sensor
def init_display():
"""初始化显示器 / Initialize display"""
if DISPLAY_MODE == "VIRT":
Display.init(Display.VIRT, width=DISPLAY_WIDTH, height=DISPLAY_HEIGHT,
fps=60)
elif DISPLAY_MODE == "LCD":
Display.init(Display.ST7701, width=DISPLAY_WIDTH, height=DISPLAY_HEIGHT,
```

### 第4页

```
print(f"发生错误 / Error occurred: {e}")
finally:
# 清理资源 / Cleanup resources
if 'sensor' in locals() and isinstance(sensor, Sensor):
sensor.stop()
Display.deinit()
os.exitpoint(os.EXITPOINT_ENABLE_SLEEP)
time.sleep_ms(100)
MediaManager.deinit()
if __name__ == "__main__":
main()
支持两种显示模式：虚拟显示器(VIRT, 1920x1080)和LCD屏幕(640x480)
根据选择的显示模式设置相应的显示分辨率
核心功能函数
init_sensor(): 初始化摄像头传感器，设置图像分辨率和格式
```


## AI字符识别

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\08.数字识别\\AI字符识别\\AI字符识别.pdf'



# K230 - AI 模型应用 + 追踪 PDF 总结


## AI人脸检测(详细)

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\11.AI\\01.face_detect\\人脸检测\\人脸检测.pdf'


## AI手势识别

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\11.AI\\04.fingure\\手势识别\\手势识别.pdf'


## AI目标检测

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\11.AI\\05.obj_detect\\目标检测\\目标检测.pdf'


## AI人体关键点

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\11.AI\\06.keypoint\\人体关键点\\人体关键点.pdf'


## AI跌倒检测

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\11.AI\\07.falldown\\跌倒检测\\跌倒检测.pdf'


## 目标追踪

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\10.tracking\\目标追踪\\目标追踪.pdf'


## 笑脸检测

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\12.AI_expand\\01-smile\\笑脸检测\\笑脸检测.pdf'


## 身份证识别

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\12.AI_expand\\02-id_card\\身份证识别\\身份证识别.pdf'


## OCR字符识别

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\12.AI_expand\\03-ocr\\OCR字符识别\\OCR字符识别.pdf'


## 口罩检测

**读取失败:** [Errno 2] No such file or directory: 'E:\\BaiduNetdiskDownload\\K230视觉模块\\12.AI_expand\\06-mask\\口罩检测\\口罩检测.pdf'


---

## 附录B: CV_lite图像处理专题 (30个案例)

> 来源: `06.CV_lite图像处理专题\`
> cv_lite是基于OpenCV底层实现的轻量图像处理模块，比OpenMV帧率高2-10倍，支持RGB888格式

### 性能对比 (480x640)
| 任务 | cv_lite(fps) | openmv(fps) |
|------|:---:|:---:|
| 灰度图find_blobs | 90 | 57 |
| 彩色图find_blobs | 80 | 44 |
| 灰度图find_circles | 24 | 1.2 |
| 彩色图find_circles | 24 | 1.2 |
| 灰度图find_rectangles | 40 | 8 |
| 彩色图find_rectangles | 38 | 4.6 |
| 灰度图find_edges | 57 | 11 |
| 彩色图find_edges | 53 | 仅支持灰度 |
| 灰度图二值化 | 90 | 90 |
| 彩色图二值化 | 90 | 40 |
| 均值滤波 | 26 | 19 |
| 高斯滤波 | 12 | 4 |
| 腐蚀/膨胀 | 90/32 | - |
| 开/闭运算 | 31/32 | - |
| 白平衡 | 47 | - |
| 曝光调节 | 65 | - |

### 案例列表
1. **cv_lite简介** - 模块概述、性能对比、数据格式说明
2. **cv_lite API参考手册** (653 KB) - 完整API文档
3. **色块识别** - 灰度图/彩色图 find_blobs
4. **圆形识别** - 灰度图/彩色图 find_circles
5. **角点识别** - 灰度图/彩色图 find_corners
6. **边缘识别** - 灰度图/彩色图 Canny算法
7. **矩形识别** - 灰度图/彩色图 find_rectangles
8. **矩形+角点识别** - 灰度图/彩色图
9. **图像二值化** - 灰度图/彩色图 binary threshold
10. **曝光调节** - 曝光补偿
11. **黑帽运算** - 形态学黑帽(Black Hat)
12. **颜色直方图** - RGB888直方图统计(77fps)
13. **闭运算** - 形态学闭运算
14. **图像膨胀** - 形态学膨胀
15. **图像腐蚀** - 形态学腐蚀
16. **高斯模糊** - Gaussian Blur
17. **梯度变换** - 形态学梯度
18. **均值模糊** - Mean Blur
19. **开运算** - 形态学开运算
20. **顶帽运算** - 形态学顶帽(Top Hat)
21. **PnP测距** - PnP算法测距
22. **矩形测距** - 识别矩形并测距
23. **灰度世界白平衡** - Gray World白平衡算法

### 使用说明
```python
import cv_lite
# 输入: ulab.numpy.ndarray (通过 image.to_numpy_ref() 获取)
# 输出: 处理后的ndarray
# RGB888 ↔ RGB565转换: img.to_rgb565()
```

## 附录C: AI大模型应用 (7个案例)

> 来源: `17.AI大模型\`

### 使用前准备
- 注册阿里云/百度云账号
- 开通AI服务(语音识别/合成/LLM/图像理解)
- 获取API Key和Secret
- K230连接WiFi网络

### 案例列表
1. **文字理解** - 调用LLM API进行文字对话
2. **语音识别** - 录音→语音转文字(STT)
3. **语音合成** - 文字→语音播报(TTS)
4. **图片理解-场景理解** - 拍照→上传→分析场景
5. **图片理解-绘画分析** - 拍照→上传→分析绘画内容
6. **AI语音交互(阿里)** - 阿里云语音交互完整方案(录音→STT→LLM→TTS→播放)
7. **使用前的准备工作** - 云端API注册配置、WiFi联网设置

### AI语音交互流程
```python
WiFi连接 → 按键触发录音 → 上传OSS → 调用语音识别API
→ 调用LLM文字理解 → 调用语音合成 → 音频播放 → 循环
```

## 附录D: 训练自己的模型 (3个案例)

> 来源: `15.训练自己的模型\`

1. **使用在线平台训练** (2.8 MB) - 在线训练平台(无需本地GPU)
2. **AI Cube V1.4用户指南** (8 MB) - 嘉楠AI Cube模型转换工具
3. **本地部署yolo训练环境** (2 MB) - 本地YOLOv训练环境搭建

## 附录E: 触摸玩法 (3个案例)

> 来源: `16.触摸玩法\`

1. **触点检测** - 获取触摸点坐标(x,y)
2. **触摸画板** - 触摸屏绘制画板
3. **触摸拍照** - 触摸触发摄像头拍照

## 附录F: 多主控通讯 - 其他MCU变体清单

以下文件夹与STM32-K230案例结构相同(17个应用)，仅接线和主控代码不同：
- `Arduino-K230/` - Arduino平台
- `ESP32-K230/` - ESP32平台  
- `Jetson-K230/` - NVIDIA Jetson平台
- `Microbit-K230/` - Micro:bit平台
- `MSPM0-K230/` - TI MSPM0平台
- `Pico-K230/` - Raspberry Pi Pico平台
- `raspberrypi-K230/` - Raspberry Pi平台
- `RDK-K230/` - RDK平台

**通用接线**: K230(5V/GND/TXD-IO9/RXD-IO10) ↔ 主控板UART
**通讯协议**: 与STM32-K230共用同一协议格式(ID 01-17)

## 附录G: 历年国赛赛题

> 来源: `19.历年国赛赛题\`

1个PDF赛题文档
