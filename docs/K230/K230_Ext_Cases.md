# K230 拓展案例 PDF 总结

## 云台-人脸追踪
**页数:** 11 | **大小:** 0.7 MB

### 第1页
```
⼈脸追踪
开篇说明
请先阅读⼆⼗四路舵机驱动板以及stm32⼊⻔教程⾥⾯的资料，了解清楚如何烧录程序、⼊⻔stm32的基础。这
样⽅便学习和烧录后⾯的程序。
器材清单
k230 x1
24路舵机驱动板 x1
7.4v电池 x1 购买
铝合⾦板 x1购买
摆放位置
摆放位置如图所⽰，可以选择我们的铝基板⻋架作为固定k230和云台的底板，也可以⾃⾏选择能固定的底板，底
盘可以㬵给粘住以免云台动的幅度⼤导致偏移，k230固定在⼆维云台上⾯,⽤电池的时候如果云台转动幅度过⼤可以适
```

### 第2页
```
实验准备
⾸先按照⼆维云台安装教程搭建好⼆维云台
硬件接线：
⼆维云台 24路舵机驱动板
X轴舵机 S1
Y轴舵机 S2
K230视觉模块 24路电机驱动板
5V 5V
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
from libs.AI2D import Ai2d
# AIBase和AI2D用来处理AI底层的逻辑
```

### 第4页
```
# _thread is the threading module, as detailed in previous chapters, no need to elaborate
further
此代码是为了获取矩形的四个点坐标，通过找⿊框的外矩形和内矩形然后确定⿊框中⼼矩形，依次来获得中⼼矩
形的四个顶点坐标。
⾃定义⼈脸检测类
# 自定义人脸检测类，继承自AIBase基类
class FaceDetectionApp(AIBase):
def __init__(self, kmodel_path, model_input_size, anchors, confidence_threshold=0.5,
nms_threshold=0.2, rgb888p_size=[224,224], display_size=[1920,1080], debug_mode=0):
# 调用基类的构造函数 / Call parent class constructor
super().__init__(kmodel_path, model_input_size, rgb888p_size, debug_mode)
# 模型文件路径 / Path to the model file
```

### 第5页
```
# 获取padding参数 / Get padding parameters
top, bottom, left, right = self.get_padding_param()
# 设置padding: [上,下,左,右], 填充值[104,117,123] / Set padding:
[top,bottom,left,right], padding value[104,117,123]
self.ai2d.pad([0, 0, 0, 0, top, bottom, left, right], 0, [104, 117, 123])
# 设置resize方法：双线性插值 / Set resize method: bilinear interpolation
self.ai2d.resize(nn.interp_method.tf_bilinear, nn.interp_mode.half_pixel)
# 构建预处理流程 / Build preprocessing pipeline
self.ai2d.build([1,3,ai2d_input_size[1],ai2d_input_size[0]],
[1,3,self.model_input_size[1],self.model_input_size[0]])
def postprocess(self, results):
with ScopedTiming("postprocess", self.debug_mode > 0):
```

### 第6页
```
ratio_h = dst_h / self.rgb888p_size[1]
ratio = min(ratio_w, ratio_h)
# 计算缩放后的新尺寸 / Calculate new dimensions after scaling
new_w = int(ratio * self.rgb888p_size[0])
new_h = int(ratio * self.rgb888p_size[1])
# 计算padding值 / Calculate padding values
dw = (dst_w - new_w) / 2
dh = (dst_h - new_h) / 2
# 返回padding参数 / Return padding parameters
return (int(round(0)),
int(round(dh * 2 + 0.1)),
int(round(0)),
```

### 第7页
```
debug_mode=0)
# 配置图像预处理 / Configure image preprocessing
face_det.config_preprocess()
# 主循环 / Main loop
while True:
with ScopedTiming("total",0): # 计时器 / Timer
img = pl.get_frame() # 获取摄像头帧图像 / Get camera frame
res = face_det.run(img) # 执行人脸检测 / Run face detection
face_det.draw_result(pl, res) # 绘制检测结果 / Draw detection results
pl.show_image() # 显示处理后的图像 / Display processed image
x,y,ok= face_det.draw_result(pl, res)
cx_h,cx_l,cx_z,cy_h,cy_l,cy_z = conversion_postion(x,y)
```

### 第8页
```
因为给stm32只是传输8位2进制数，所以最⾼传输数据为255，⽽我们K230的采⽤的是640x480因此需要对其坐
标进⾏分割，将640拆成3帧数据进⾏传输。
关键代码解析
6.stm32
control.c
uint8_t get_point2_p() //处理坐标函数
uint8_t lable, load_1, load_2 ,load_3 ,ret=0;
if(DataDecode1(&Uart3_RingBuff,&lable, &load_1, &load_2,&load_3) == 0){
if(lable == 0x00){
rec_step_p[0][0] = load_1 + load_2 + load_3 ;
// ret=1;
} else if(lable == 0xff){
```

--- 耗时: 1.1s ---

## 云台-颜色追踪
**页数:** 13 | **大小:** 0.7 MB

### 第1页
```
颜⾊追踪
开篇说明
请先阅读⼆⼗四路舵机驱动板以及stm32⼊⻔教程⾥⾯的资料，了解清楚如何烧录程序、⼊⻔stm32的基础。这
样⽅便学习和烧录后⾯的程序。
器材清单
k230 x1
24路舵机驱动板 x1
7.4v电池 x1 购买
铝合⾦板 x1购买
摆放位置
摆放位置如图所⽰，可以选择我们的铝基板⻋架作为固定k230和云台的底板，也可以⾃⾏选择能固定的底板，底
盘可以㬵给粘住以免云台动的幅度⼤导致偏移，k230固定在⼆维云台上⾯,⽤电池的时候如果云台转动幅度过⼤可以适
```

### 第2页
```
实验准备
⾸先按照⼆维云台安装教程搭建好⼆维云台
硬件接线：
⼆维云台 24路舵机驱动板
X轴舵机 S1
Y轴舵机 S2
K230视觉模块 24路电机驱动板
5V 5V
GND GND
TX RX3
RX TX3
注意:插舵机的线时⼀定要将⻩⾊线对准24路舵机驱动板的⻩⾊GPIO⼝，褐⾊线对准24路舵机驱动板的⿊⾊GPIO
```

### 第3页
```
代码解析
5.K230
完整代码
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

### 第4页
```
global last_cx
global last_cy
"""处理检测到的色块 / Process detected color blobs"""
for blob in blobs:
img.draw_rectangle(blob[0:4], color=color, thickness=4)
img.draw_cross(blob[5], blob[6], color=color, thickness=2)
cx = blob[0]
cy = blob[1]
last_cx = cx#更新坐标
last_cy = cy#更新坐标
return cx, cy, 1
return last_cx, last_cy, 0
```

### 第5页
```
clock = time.clock()
# 选择要检测的颜色索引 (0:红, 1:绿, 2:蓝) / Select color index to detect
color_index = 1 # 可以修改这个值来选择检测不同的颜色
threshold = THRESHOLDS[color_index]
detect_color = get_closest_rgb(threshold)
while True:
clock.tick()
img = sensor.snapshot()
# 检测指定颜色 / Detect specified color
blobs = img.find_blobs([threshold], area_threshold=5000, merge=True)
if blobs:
x,y,ok= process_blobs(img, blobs, detect_color)
```

### 第6页
```
x_h = x
x_l = 0
x_z = 0
if y > 510:
y_h = 255
y_l = 255
y_z = y-255-255
elif 510>=y>=255:
y_h = 255
y_l = y-255
y_z = 0
else:
```

*(第7页: 图片/无文字)*

*(第8页: 图片/无文字)*

--- 耗时: 0.7s ---

## 云台-水果分拣
**页数:** 11 | **大小:** 1.9 MB

### 第1页
```
⽔果分拣
开篇说明
请先阅读⼆⼗四路舵机驱动板以及stm32⼊⻔教程⾥⾯的资料，了解清楚如何烧录程序、⼊⻔stm32的基础。这
样⽅便学习和烧录后⾯的程序。
器材清单
k230 x1
24路舵机驱动板 x1
7.4v电池 x1 购买
铝合⾦板 x1购买
摆放位置
摆放位置如图所⽰，可以选择我们的铝基板⻋架作为固定k230和云台的底板，也可以⾃⾏选择能固定的底板，底
盘可以㬵给粘住以免云台动的幅度⼤导致偏移，k230固定在⼆维云台上⾯,⽤电池的时候如果云台转动幅度过⼤可以适
```

### 第2页
```
实验准备
⾸先按照⼆维云台安装教程搭建好⼆维云台
硬件接线：
⼆维云台 24路舵机驱动板
X轴舵机 S1
Y轴舵机 S2
K230视觉模块 24路电机驱动板
5V 5V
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
识别苹果
识别⾹蕉
```

*(第4页: 图片/无文字)*

### 第5页
```
主要⼯作原理：
1. 从摄像头获取实时视频流
2. 对每⼀帧进⾏预处理，调整尺⼨以适配模型输⼊要求
3. 将处理后的图像送⼊神经⽹络进⾏推理
4. 根据置信度阈值筛选分类结果
5. 在显⽰界⾯上绘制识别结果
6. 循环处理下⼀帧
导⼊依赖
from libs.PipeLine import PipeLine, ScopedTiming
from libs.YOLO import YOLOv5
import os,sys,gc
import ulab.numpy as np
```

### 第6页
```
try:
while True:
os.exitpoint()
with ScopedTiming("total",1):
# 逐帧推理
img=pl.get_frame()
res=yolo.run(img)
flag=res[0]
if flag == -1:
uart.write(bytearray([0x55,0xaa,0x00,0xfa]))
if flag == 0:
uart.write(bytearray([0x55,0xaa,0xff,0xfa]))
```

### 第7页
```
TIM_ITConfig(TIM1,TIM_IT_Update, ENABLE);
TIM_Cmd(TIM4, ENABLE);
USART_Cmd(USART3, ENABLE);
get_active();
if(mode_flag==0&&rec_step_p[0][0]==1){
USART_Cmd(USART3, DISABLE);
go_to_point(0, 0, 400, 0);
go_to_point(400, 0, 0, 0);
rec_step_p[0][0]=0;
mode_flag=1;
if(mode_flag==0&&rec_step_p[0][1]==1){
USART_Cmd(USART3, DISABLE);
```

### 第8页
```
set_target(going_x, going_y);
此代码是将得到的两点坐标进⾏细分，从⽽是将矩形的2个点分成许多个点，然后许多点之间做pid运算，使得舵
机运动更加精准。
void go_to(uint16_t now_x, uint16_t now_y, uint16_t targ_x, uint16_t targ_y)
uint16_t i;
float step_num = 100;/* 250²½ */
float step_x, step_y; /* ²½½øÖµ */
float going_x = now_x, going_y = now_y; /* µ±Ç°Ä¿±êÖµ*/
step_x = (targ_x - now_x) / step_num;
step_y = (targ_y - now_y) / step_num;
for(i = 0; i < step_num;i++){
kfp_x.source = step_x;
```

--- 耗时: 0.6s ---

## 云台-石头剪刀布
**页数:** 14 | **大小:** 0.8 MB

### 第1页
```
⽯头剪⼑布
开篇说明
请先阅读⼆⼗四路舵机驱动板以及stm32⼊⻔教程⾥⾯的资料，了解清楚如何烧录程序、⼊⻔stm32的基础。这
样⽅便学习和烧录后⾯的程序。
器材清单
k230 x1
24路舵机驱动板 x1
7.4v电池 x1 购买
铝合⾦板 x1购买
摆放位置
摆放位置如图所⽰，可以选择我们的铝基板⻋架作为固定k230和云台的底板，也可以⾃⾏选择能固定的底板，底
盘可以㬵给粘住以免云台动的幅度⼤导致偏移，k230固定在⼆维云台上⾯,⽤电池的时候如果云台转动幅度过⼤可以适
```

### 第2页
```
实验准备
⾸先按照⼆维云台安装教程搭建好⼆维云台
硬件接线：
⼆维云台 24路舵机驱动板
X轴舵机 S1
Y轴舵机 S2
K230视觉模块 24路电机驱动板
5V 5V
GND GND
TX RX3
RX TX3
注意:插舵机的线时⼀定要将⻩⾊线对准24路舵机驱动板的⻩⾊GPIO⼝，褐⾊线对准24路舵机驱动板的⿊⾊GPIO
```

### 第3页
```
关键代码解析
5.K230
代码讲解
这是⼀个基于⼿势识别的猜拳游戏程序。主要包含以下⼏个部分:
1. ⼿掌检测类 (HandDetApp) 和⼿势关键点分类类 (HandKPClassApp)
这两个类分别实现了⼿掌检测和⼿势关键点识别的功能,为猜拳游戏提供底层⽀持。
它们封装了图像预处理、模型推理和后处理等操作,为上层逻辑提供统⼀的接⼝。
2. 猜拳游戏类 (FingerGuess)
这个类负责整个猜拳游戏的执⾏逻辑。
它会⾸先调⽤⼿掌检测和关键点分类模型,获取⽤⼾当前的⼿势。
然后根据不同的游戏模式(必赢、必输、多局),⽣成对应的电脑出拳,并判断胜负。
最后将游戏过程和结果绘制到屏幕上显⽰。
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
3. ⼿势识别流程/Gesture Recognition Flow:
配置预处理流程/Configure preprocessing
```

### 第5页
```
绘制检测结果/Draw detection
绘制⼿势识别结果/Draw gesture recognition
更新显⽰/Update display
5. 游戏逻辑/Game Logic:
处理游戏逻辑/Process game logic
检查游戏状态/Check game state
初始化新回合/Initialize new round
更新玩家和AI的得分/Update player and AI scores
显⽰最终结果/Display final result
关键代码
# 猜拳游戏任务类 / Rock-paper-scissors game task class
class FingerGuess:
```

### 第6页
```
self.counts_guess = -1
# 猜拳次数 计数 / Count of rock-paper-scissors rounds
self.player_win = 0
# 玩家 赢次计数 / Player win count
self.k230_win = 0
# k230 赢次计数 / K230 win count
self.sleep_end = False
# 是否 停顿 / Whether to pause
self.set_stop_id = True
# 是否 暂停猜拳 / Whether to suspend the game
self.LIBRARY = ["fist", "yeah", "five"]
# 猜拳 石头剪刀布 三种方案的dict / Dictionary of three rock-paper-scissors options
```

### 第7页
```
pl.osd_img.draw_string_advanced(self.display_size[0] // 2 - 50,
self.display_size[1] // 2 - 50, 30, "请保证只有一只手入镜 Make sure only one hand on the
screen", color=(255, 255, 0, 0))
elif (self.guess_mode == 0):
draw_img_np = np.zeros((self.display_size[1], self.display_size[0], 4),
dtype=np.uint8)
draw_img = image.Image(self.display_size[0], self.display_size[1],
image.ARGB8888, alloc=image.ALLOC_REF, data=draw_img_np)
if (gesture_res[0] == "fist"):
draw_img_np[:400, :400, :] = self.shear_image
elif (gesture_res[0] == "five"):
draw_img_np[:400, :400, :] = self.fist_image
```

### 第8页
```
else:
draw_img.draw_string_advanced(self.display_size[0] // 2 - 50,
self.display_size[1] // 2 - 50, 30, "平局 | tie", color=(255, 255, 0, 0))
self.counts_guess = -1
self.player_win = 0
self.k230_win = 0
self.sleep_end = True
else:
if (self.set_stop_id):
if (self.counts_guess == -1 and (gesture_res[0] == "fist" or
gesture_res[0] == "yeah" or gesture_res[0] == "five")):
self.counts_guess = 0
```

--- 耗时: 1.2s ---

## 云台-手势识别
**页数:** 14 | **大小:** 0.7 MB

### 第1页
```
⼿势识别
开篇说明
请先阅读⼆⼗四路舵机驱动板以及stm32⼊⻔教程⾥⾯的资料，了解清楚如何烧录程序、⼊⻔stm32的基础。这
样⽅便学习和烧录后⾯的程序。
器材清单
k230 x1
24路舵机驱动板 x1
7.4v电池 x1 购买
铝合⾦板 x1购买
摆放位置
摆放位置如图所⽰，可以选择我们的铝基板⻋架作为固定k230和云台的底板，也可以⾃⾏选择能固定的底板，底
盘可以㬵给粘住以免云台动的幅度⼤导致偏移，k230固定在⼆维云台上⾯,⽤电池的时候如果云台转动幅度过⼤可以适
```

### 第2页
```
实验准备
⾸先按照⼆维云台安装教程搭建好⼆维云台
硬件接线：
⼆维云台 24路舵机驱动板
X轴舵机 S1
Y轴舵机 S2
K230视觉模块 24路电机驱动板
5V 5V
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
# 手掌检测模式 / Hand detection mode
det_boxes = self.hand_det.run(input_np)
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
if self.cur_state == self.TRIGGER:
# 触发状态下的处理 / Processing in trigger state
```

### 第5页
```
else: # 向左 / Leftward
if (self.pre_state != self.LEFT):
self.vec_flag.append(self.pre_state)
if ((len(self.vec_flag) > 10) or (self.pre_state == self.LEFT) or
(self.pre_state == self.TRIGGER)):
draw_img_np[:self.bin_width,:self.bin_height,:] = self.zuo_argb
self.cur_state = self.LEFT
self.m_start = time.time_ns()
self.his_logit = []
else:
# 非触发状态下的处理 / Processing in non-trigger state
idx, avg_logit = output1, output2[0]
```

### 第6页
```
self.pre_state = self.RIGHT
else:
self.his_logit.clear()
elif (self.cur_state == self.DOWN):
draw_img_np[:self.bin_height,:self.bin_width,:] = self.xia_argb
if ((idx==18)or(idx==13)):
self.vec_flag.clear()
if (((avg_logit[idx] >= 0.4) and (len(self.his_logit) >= 2)) or
((avg_logit[idx] >= 0.3) and (len(self.his_logit) >= 3))):
self.s_start = time.time_ns()
self.cur_state = self.TRIGGER
self.draw_state = self.UP
```

### 第7页
```
draw_img.draw_string_advanced(self.display_size[0]//2-50,
self.display_size[1]//2-50, 32, "向左 LEFT")
gesture_dir = "LEFT"
elif (self.draw_state == self.DOWN):
draw_img.draw_arrow(self.display_size[0]//2,self.display_size[1]//2,self.display_size[0]//2
,self.display_size[1]//2+100, (155,170,190,230), thickness=13) #
判断为向下挥动时，画一个向下的箭头
draw_img.draw_string_advanced(self.display_size[0]//2-
50,self.display_size[1]//2-50,32,"向下 DOWN")
gesture_dir = "DOWN"
elif (self.draw_state == self.RIGHT):
draw_img.draw_arrow(self.display_size[0]//2,self.display_size[1]//2,self.display_size[0]//2
```

*(第8页: 图片/无文字)*

--- 耗时: 1.2s ---

## 云台-人体识别报警
**页数:** 18 | **大小:** 0.8 MB

### 第1页
```
⼈体识别报警追踪
开篇说明
请先阅读⼆⼗四路舵机驱动板以及stm32⼊⻔教程⾥⾯的资料，了解清楚如何烧录程序、⼊⻔stm32的基础。这
样⽅便学习和烧录后⾯的程序。
器材清单
k230 x1
24路舵机驱动板 x1
7.4v电池 x1 购买
铝合⾦板 x1购买
摆放位置
摆放位置如图所⽰，可以选择我们的铝基板⻋架作为固定k230和云台的底板，也可以⾃⾏选择能固定的底板，底
盘可以㬵给粘住以免云台动的幅度⼤导致偏移，k230固定在⼆维云台上⾯,⽤电池的时候如果云台转动幅度过⼤可以适
```

### 第2页
```
实验准备
⾸先按照⼆维云台安装教程搭建好⼆维云台
硬件接线：
⼆维云台 24路舵机驱动板
X轴舵机 S1
Y轴舵机 S2
K230视觉模块 24路电机驱动板
5V 5V
GND GND
TX RX3
RX TX3
注意:插舵机的线时⼀定要将⻩⾊线对准24路舵机驱动板的⻩⾊GPIO⼝，褐⾊线对准24路舵机驱动板的⿊⾊GPIO
```

### 第3页
```
关键代码解析
5.K230
代码结构
主程序流程：
初始化PipeLine
创建PipeLine实例
执⾏Demo函数
Demo执⾏流程：
初始化参数（模型路径、阈值等）
初始化⼈体检测类
进⼊主循环处理图像
⼈体检测类功能：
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
x_l = 255
x_z = x-255-255
```

### 第5页
```
labels: 标签列表
(labels: List of labels)
anchors: 检测anchors设置
(anchors: Detection anchor settings)
confidence_threshold: 置信度阈值
(confidence_threshold: Confidence threshold)
nms_threshold: nms阈值
(nms_threshold: NMS threshold)
nms_option: nms是否开启
(nms_option: Whether NMS is enabled)
strides: 特征图降采样倍数
(strides: Feature map downsampling factor)
```

### 第6页
```
self.ai2d.set_ai2d_dtype(nn.ai2d_format.NCHW_FMT, nn.ai2d_format.NCHW_FMT, np.uint8,
np.uint8)
# 配置预处理操作，这里使用了pad和resize，Ai2d支持crop/shift/pad/resize/affine，具体代码请打
开/sdcard/app/libs/AI2D.py查看
# (Configure preprocessing operations, using pad and resize here, Ai2d supports
crop/shift/pad/resize/affine)
def config_preprocess(self, input_image_size=None):
配置模型输入数据的预处理操作
(Configure preprocessing operations for model input data)
input_image_size: 输入图像尺寸，如果为None则使用默认rgb888p_size
(input_image_size: Input image size, if None uses default rgb888p_size)
with ScopedTiming("set preprocess config", self.debug_mode > 0):
```

### 第7页
```
# (Draw results)
def draw_result(self, pl, dets):
在画布上绘制人体检测结果
(Draw person detection results on the canvas)
pl: 画布对象
(pl: Canvas object)
dets: 检测结果
(dets: Detection results)
with ScopedTiming("display_draw", self.debug_mode > 0):
if dets:
pl.osd_img.clear()
for det_box in dets:
```

### 第8页
```
uart.write(bytearray([0x55,0xaa,0xff,int(cy_h),int(cy_l),int(cy_z),0xfa]))
else:
pl.osd_img.clear()
# 计算padding参数
# (Calculate padding parameters)
def get_padding_param(self):
计算将输入图像等比缩放到模型输入尺寸时需要的padding参数
(Calculate the padding parameters required to proportionally scale the input image
to the model input size)
padding参数 [top, bottom, left, right]
(Padding parameters [top, bottom, left, right])
dst_w = self.model_input_size[0]
```

--- 耗时: 1.1s ---

## MSPM0-OCR字符识别
**页数:** 9 | **大小:** 4.3 MB

### 第1页
```
OCR字符识别动作
1.开篇说明
本案例使用到的电机驱动板是亚博的四路电机驱动板，如果使用该驱动板，请先阅读四路电机驱动板资
料中的《电机介绍以及用法》，了解清楚自己现使用的电机参数、接线方式、供电电压。以免造成烧坏
主板或者电机的后果。
2.实验准备
轮式小车底盘、4*L520电机、12V锂电池、K230视觉模块、亚博MSPM0G3507核心板。
4个电机接口对应小车的关系如下：
M1 -> 左上电机(小车的左前轮) M3 -> 右上电机(小车的右前轮)
M2 -> 左下电机(小车的左后轮) M4 -> 右下电机(小车的右后轮)
硬件接线
接线引脚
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
A H1A
B H1B
GND GND
M1 M1+
```

### 第3页
```
字符识别动作目前仅
对"FORWARD"、"BACKWARD"、"LEFT"、"RIGHT"、"ROTATELEFT"、"ROTATERIGHT"。这六个指令有
反应，支持全部大写或者全部小写。
4.代码解析
main.c
#define MOTOR_TYPE 5 //1:520电机 2:310电机 3:测速码盘TT电机 4:TT直流减速电机 5:L型520
//1:520 motor 2:310 motor 3:speed code disc TT motor 4:TT
DC reduction motor 5:L type 520 motor
//修改当前要运行的颜色案例 Modify the color case currently being run
ColorMode color_mode = 1; //1:巡线、2:跟踪 1: Patrol, 2: Tracking
//选择是否在初始化完成后，小车自主向前走，0为否，1为是(自主避让案例使用)
//Select whether the car moves forward autonomously after initialization is
```

### 第4页
```
MOTOR_TYPE：用于设置使用的电机类型，根据自己现使用的电机对照着注释修改对应的数字。
color_mode：要运行视觉巡线案例的时候使用1，如果是颜色跟踪案例的时候使用2
Car_Auto_Drive：控制小车在初始化后自动前进，默认为0，不自动前进。只有使用自主避让案例的时候
需要开启
USART_Init：系统、串口的初始化函数。
Set_Motor：与四路电机驱动板通信，设置电机相关参数
Pto_Loop：持续处理接收到的K230的消息。
yb_protocol.c
* @Brief: 数据分析 Data analysis
* @Note:
* @Parm: 传入接受到的一个数据帧和长度 Pass in a received data frame and length
* @Retval:
```

### 第5页
```
for (i = 0; i < 2; i++)
values[i] = Pto_Char_To_Int((char*)data_buf+field_index[i]+1);
uint8_t pto_len = values[0];
uint8_t pto_id = values[1];
ParseCommonFields(pto_id,data_buf,pto_len,field_index,data_index,values,msgs);
//获取数据函数 Get data function
void ParseCommonFields(
int func_index, // 功能索引（对应func_table中的位置） Function index
(corresponding to the position in func_table)
uint8_t *data_buf, // 原始数据缓冲区 Raw data buffer
uint8_t num, // 数据总长度（含头尾） Total length of data (including
head and tail)
```

### 第6页
```
将接收到的符合协议的数据进行解析，获取数据中的功能ID号、携带的数据信息，并执行对应功能
的处理函数。本工程使用元数据解析的方法。核心思想是将协议格式的描述（字段位置、类型等）与解
析逻辑分离，通过数据结构（如结构体数组）定义协议格式，解析函数根据这些描述自动处理数据。
协议中含有不同类型的数据也可以解析出来，想了解实现细节可以自行研究，不作过多的解答。此
函数已适配了本店所有的K230通讯协议，不用完全理解也可以正常使用。
bsp_motor_iic.c
//只能控制带编码器类型的电机 Can only control motors with encoders
//传入参数:4个电机的速度 Input parameters: speed of 4 motors
void control_speed(int16_t m1,int16_t m2 ,int16_t m3,int16_t m4)
static uint8_t speed[8];
speed[0] = (m1>>8)&0xff;
speed[1] = (m1)&0xff;
```

### 第7页
```
control_speed：控制电机的速度。它将传入的四个电机速度值拆分成高低字节，然后通过I2C协议发
送给电机控制器来设置电机的速度。
control_pwm：控制电机的PWM（脉宽调制）值。它将传入的四个电机的PWM值拆分成高低字节，通
过I2C协议发送给电机控制器来控制电机的转速和方向。
app_motor.c
//控制小车运行，输入的参数分别为x、y、z三个轴上的速度值
//Control the movement of the car. The input parameters are the speed values on
the x, y, and z axes.
void Motion_Car_Control(int16_t V_x, int16_t V_y, int16_t V_z)
float robot_APB = Motion_Get_APB();
speed_lr = 0;
speed_fb = V_x;
```

### 第8页
```
void OCRrec_Actions(const char* msg)
if(strcmp(msg,"FORWARD")==0 || strcmp(msg,"forward")==0)
DEBUG_PRINT("FORWARD!\r\n");
Motion_Car_Control(200,0,0);
delay_ms(1000);
delay_ms(1000);
Motion_Car_Control(0,0,0);
else if(strcmp(msg,"BACKWARD")==0 || strcmp(msg,"backward")==0)
DEBUG_PRINT("BACKWARD!\r\n");
Motion_Car_Control(-200,0,0);
delay_ms(1000);
delay_ms(1000);
```

--- 耗时: 0.8s ---

## MSPM0-二维码识别
**页数:** 9 | **大小:** 4.5 MB

### 第1页
```
二维码识别动作
1.开篇说明
本案例使用到的电机驱动板是亚博的四路电机驱动板，如果使用该驱动板，请先阅读四路电机驱动板资
料中的《电机介绍以及用法》，了解清楚自己现使用的电机参数、接线方式、供电电压。以免造成烧坏
主板或者电机的后果。
2.实验准备
轮式小车底盘、4*L520电机、12V锂电池、K230视觉模块、亚博MSPM0G3507核心板。
4个电机接口对应小车的关系如下：
M1 -> 左上电机(小车的左前轮) M3 -> 右上电机(小车的右前轮)
M2 -> 左下电机(小车的左后轮) M4 -> 右下电机(小车的右后轮)
硬件接线
接线引脚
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
A H1A
B H1B
GND GND
M1 M1+
```

### 第3页
```
二维码动作目前仅对"FORWARD"、"BACKWARD"、"LEFT"、"RIGHT"、"ROTATE LEFT"、"ROTATE
RIGHT"。这六个指令有反应，支持全部大写或者全部小写。
4.代码解析
main.c
#define MOTOR_TYPE 5 //1:520电机 2:310电机 3:测速码盘TT电机 4:TT直流减速电机 5:L型520
//1:520 motor 2:310 motor 3:speed code disc TT motor 4:TT
DC reduction motor 5:L type 520 motor
//修改当前要运行的颜色案例 Modify the color case currently being run
ColorMode color_mode = 1; //1:巡线、2:跟踪 1: Patrol, 2: Tracking
//选择是否在初始化完成后，小车自主向前走，0为否，1为是(自主避让案例使用)
//Select whether the car moves forward autonomously after initialization is
completed, 0 for no, 1 for yes (used in autonomous avoidance cases)
```

### 第4页
```
MOTOR_TYPE：用于设置使用的电机类型，根据自己现使用的电机对照着注释修改对应的数字。
color_mode：要运行视觉巡线案例的时候使用1，如果是颜色跟踪案例的时候使用2
Car_Auto_Drive：控制小车在初始化后自动前进，默认为0，不自动前进。只有使用自主避让案例的时候
需要开启
USART_Init：系统、串口的初始化函数。
Set_Motor：与四路电机驱动板通信，设置电机相关参数
Pto_Loop：持续处理接收到的K230的消息。
yb_protocol.c
* @Brief: 数据分析 Data analysis
* @Note:
* @Parm: 传入接受到的一个数据帧和长度 Pass in a received data frame and length
* @Retval:
```

### 第5页
```
values[i] = Pto_Char_To_Int((char*)data_buf+field_index[i]+1);
uint8_t pto_len = values[0];
uint8_t pto_id = values[1];
ParseCommonFields(pto_id,data_buf,pto_len,field_index,data_index,values,msgs);
//获取数据函数 Get data function
void ParseCommonFields(
int func_index, // 功能索引（对应func_table中的位置） Function index
(corresponding to the position in func_table)
uint8_t *data_buf, // 原始数据缓冲区 Raw data buffer
uint8_t num, // 数据总长度（含头尾） Total length of data (including
head and tail)
uint8_t *field_index, // 字段分隔符位置数组（逗号的位置） Array of field
```

### 第6页
```
将接收到的符合协议的数据进行解析，获取数据中的功能ID号、携带的数据信息，并执行对应功能
的处理函数。本工程使用元数据解析的方法。核心思想是将协议格式的描述（字段位置、类型等）与解
析逻辑分离，通过数据结构（如结构体数组）定义协议格式，解析函数根据这些描述自动处理数据。
协议中含有不同类型的数据也可以解析出来，想了解实现细节可以自行研究，不作过多的解答。此
函数已适配了本店所有的K230通讯协议，不用完全理解也可以正常使用。
bsp_motor_iic.c
//只能控制带编码器类型的电机 Can only control motors with encoders
//传入参数:4个电机的速度 Input parameters: speed of 4 motors
void control_speed(int16_t m1,int16_t m2 ,int16_t m3,int16_t m4)
static uint8_t speed[8];
speed[0] = (m1>>8)&0xff;
speed[1] = (m1)&0xff;
```

### 第7页
```
control_speed：控制电机的速度。它将传入的四个电机速度值拆分成高低字节，然后通过I2C协议发
送给电机控制器来设置电机的速度。
control_pwm：控制电机的PWM（脉宽调制）值。它将传入的四个电机的PWM值拆分成高低字节，通
过I2C协议发送给电机控制器来控制电机的转速和方向。
app_motor.c
//控制小车运行，输入的参数分别为x、y、z三个轴上的速度值
//Control the movement of the car. The input parameters are the speed values on
the x, y, and z axes.
void Motion_Car_Control(int16_t V_x, int16_t V_y, int16_t V_z)
float robot_APB = Motion_Get_APB();
speed_lr = 0;
speed_fb = V_x;
```

### 第8页
```
void QRCode_Action(const char* msg)
if(strcmp(msg,"FORWARD")==0 || strcmp(msg,"forward")==0)//如果识别到的内容为
forward或者FORWARD If the recognized content is forward or FORWARD
DEBUG_PRINT("FORWARD!\r\n");
Motion_Car_Control(200,0,0);//前进两秒后停下 Go forward for two seconds
and then stop
delay_ms(1000);
delay_ms(1000);
Motion_Car_Control(0,0,0);
else if(strcmp(msg,"BACKWARD")==0 || strcmp(msg,"backward")==0)
DEBUG_PRINT("BACKWARD!\r\n");
Motion_Car_Control(-200,0,0);
```

--- 耗时: 0.8s ---

## MSPM0-人体跟随
**页数:** 9 | **大小:** 4.3 MB

### 第1页
```
人体跟随
1.开篇说明
本案例使用到的电机驱动板是亚博的四路电机驱动板，如果使用该驱动板，请先阅读四路电机驱动板资
料中的《电机介绍以及用法》，了解清楚自己现使用的电机参数、接线方式、供电电压。以免造成烧坏
主板或者电机的后果。
2.实验准备
轮式小车底盘、4*L520电机、12V锂电池、K230视觉模块、亚博MSPM0G3507核心板。
4个电机接口对应小车的关系如下：
M1 -> 左上电机(小车的左前轮) M3 -> 右上电机(小车的右前轮)
M2 -> 左下电机(小车的左后轮) M4 -> 右下电机(小车的右后轮)
硬件接线
接线引脚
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
A H1A
B H1B
GND GND
M1 M1+
```

### 第3页
```
如果对跟随的效果不满意，可以修改ProtocolHub工程中app_motor.c文件的PID值。
4.代码解析
main.c
#define MOTOR_TYPE 5 //1:520电机 2:310电机 3:测速码盘TT电机 4:TT直流减速电机 5:L型520
//1:520 motor 2:310 motor 3:speed code disc TT motor 4:TT
DC reduction motor 5:L type 520 motor
//修改当前要运行的颜色案例 Modify the color case currently being run
ColorMode color_mode = 1; //1:巡线、2:跟踪 1: Patrol, 2: Tracking
//选择是否在初始化完成后，小车自主向前走，0为否，1为是(自主避让案例使用)
//Select whether the car moves forward autonomously after initialization is
completed, 0 for no, 1 for yes (used in autonomous avoidance cases)
int Car_Auto_Drive = 0;
```

### 第4页
```
delay_ms(10);
MOTOR_TYPE：用于设置使用的电机类型，根据自己现使用的电机对照着注释修改对应的数字。
color_mode：要运行视觉巡线案例的时候使用1，如果是颜色跟踪案例的时候使用2
Car_Auto_Drive：控制小车在初始化后自动前进，默认为0，不自动前进。只有使用自主避让案例的时候
需要开启
USART_Init：系统、串口的初始化函数。
Set_Motor：与四路电机驱动板通信，设置电机相关参数
Pto_Loop：持续处理接收到的K230的消息。
yb_protocol.c
* @Brief: 数据分析 Data analysis
* @Note:
* @Parm: 传入接受到的一个数据帧和长度 Pass in a received data frame and length
```

### 第5页
```
//解析长度与功能ID Parsing length and function ID
for (i = 0; i < 2; i++)
values[i] = Pto_Char_To_Int((char*)data_buf+field_index[i]+1);
uint8_t pto_len = values[0];
uint8_t pto_id = values[1];
ParseCommonFields(pto_id,data_buf,pto_len,field_index,data_index,values,msgs);
//获取数据函数 Get data function
void ParseCommonFields(
int func_index, // 功能索引（对应func_table中的位置） Function index
(corresponding to the position in func_table)
uint8_t *data_buf, // 原始数据缓冲区 Raw data buffer
uint8_t num, // 数据总长度（含头尾） Total length of data (including
```

### 第6页
```
将接收到的符合协议的数据进行解析，获取数据中的功能ID号、携带的数据信息，并执行对应功能
的处理函数。本工程使用元数据解析的方法。核心思想是将协议格式的描述（字段位置、类型等）与解
析逻辑分离，通过数据结构（如结构体数组）定义协议格式，解析函数根据这些描述自动处理数据。
协议中含有不同类型的数据也可以解析出来，想了解实现细节可以自行研究，不作过多的解答。此
函数已适配了本店所有的K230通讯协议，不用完全理解也可以正常使用。
bsp_motor_iic.c
//只能控制带编码器类型的电机 Can only control motors with encoders
//传入参数:4个电机的速度 Input parameters: speed of 4 motors
void control_speed(int16_t m1,int16_t m2 ,int16_t m3,int16_t m4)
static uint8_t speed[8];
speed[0] = (m1>>8)&0xff;
speed[1] = (m1)&0xff;
```

### 第7页
```
control_speed：控制电机的速度。它将传入的四个电机速度值拆分成高低字节，然后通过I2C协议发
送给电机控制器来设置电机的速度。
control_pwm：控制电机的PWM（脉宽调制）值。它将传入的四个电机的PWM值拆分成高低字节，通
过I2C协议发送给电机控制器来控制电机的转速和方向。
app_motor.c
//控制小车运行，输入的参数分别为x、y、z三个轴上的速度值
//Control the movement of the car. The input parameters are the speed values on
the x, y, and z axes.
void Motion_Car_Control(int16_t V_x, int16_t V_y, int16_t V_z)
float robot_APB = Motion_Get_APB();
speed_lr = 0;
speed_fb = V_x;
```

### 第8页
```
void HumanBody_Track(int x,int w,int h)
if(!Wait_Flag)
delay_ms(1000);//delay 1s
Wait_Flag = 1;
return;
if(Wait_Flag && !SetTarget_Flag)
SetTarget_Flag = 1;
target_area = w*h/100;
DEBUG_PRINT("target_area:%d\r\n",target_area);
int now_area = w*h/100;
int16_t err = 260 - x;
DEBUG_PRINT("x:%d, CENTER:%d\r\n", x, 260);
```

--- 耗时: 0.8s ---

## MSPM0-人脸追踪
**页数:** 9 | **大小:** 4.3 MB

### 第1页
```
人脸追踪
1.开篇说明
本案例使用到的电机驱动板是亚博的四路电机驱动板，如果使用该驱动板，请先阅读四路电机驱动板资
料中的《电机介绍以及用法》，了解清楚自己现使用的电机参数、接线方式、供电电压。以免造成烧坏
主板或者电机的后果。
2.实验准备
轮式小车底盘、4*L520电机、12V锂电池、K230视觉模块、亚博MSPM0G3507核心板。
4个电机接口对应小车的关系如下：
M1 -> 左上电机(小车的左前轮) M3 -> 右上电机(小车的右前轮)
M2 -> 左下电机(小车的左后轮) M4 -> 右下电机(小车的右后轮)
硬件接线
接线引脚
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
A H1A
B H1B
GND GND
M1 M1+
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
//Select whether the car moves forward autonomously after initialization is
completed, 0 for no, 1 for yes (used in autonomous avoidance cases)
int Car_Auto_Drive = 0;
int main(void)
```

### 第4页
```
MOTOR_TYPE：用于设置使用的电机类型，根据自己现使用的电机对照着注释修改对应的数字。
color_mode：要运行视觉巡线案例的时候使用1，如果是颜色跟踪案例的时候使用2
Car_Auto_Drive：控制小车在初始化后自动前进，默认为0，不自动前进。只有使用自主避让案例的时候
需要开启
USART_Init：系统、串口的初始化函数。
Set_Motor：与四路电机驱动板通信，设置电机相关参数
Pto_Loop：持续处理接收到的K230的消息。
yb_protocol.c
* @Brief: 数据分析 Data analysis
* @Note:
* @Parm: 传入接受到的一个数据帧和长度 Pass in a received data frame and length
* @Retval:
```

### 第5页
```
uint8_t pto_len = values[0];
uint8_t pto_id = values[1];
ParseCommonFields(pto_id,data_buf,pto_len,field_index,data_index,values,msgs);
//获取数据函数 Get data function
void ParseCommonFields(
int func_index, // 功能索引（对应func_table中的位置） Function index
(corresponding to the position in func_table)
uint8_t *data_buf, // 原始数据缓冲区 Raw data buffer
uint8_t num, // 数据总长度（含头尾） Total length of data (including
head and tail)
uint8_t *field_index, // 字段分隔符位置数组（逗号的位置） Array of field
separator positions (positions of commas)
```

### 第6页
```
将接收到的符合协议的数据进行解析，获取数据中的功能ID号、携带的数据信息，并执行对应功能
的处理函数。本工程使用元数据解析的方法。核心思想是将协议格式的描述（字段位置、类型等）与解
析逻辑分离，通过数据结构（如结构体数组）定义协议格式，解析函数根据这些描述自动处理数据。
协议中含有不同类型的数据也可以解析出来，想了解实现细节可以自行研究，不作过多的解答。此
函数已适配了本店所有的K230通讯协议，不用完全理解也可以正常使用。
bsp_motor_iic.c
//只能控制带编码器类型的电机 Can only control motors with encoders
//传入参数:4个电机的速度 Input parameters: speed of 4 motors
void control_speed(int16_t m1,int16_t m2 ,int16_t m3,int16_t m4)
static uint8_t speed[8];
speed[0] = (m1>>8)&0xff;
speed[1] = (m1)&0xff;
```

### 第7页
```
control_speed：控制电机的速度。它将传入的四个电机速度值拆分成高低字节，然后通过I2C协议发
送给电机控制器来设置电机的速度。
control_pwm：控制电机的PWM（脉宽调制）值。它将传入的四个电机的PWM值拆分成高低字节，通
过I2C协议发送给电机控制器来控制电机的转速和方向。
app_motor.c
//控制小车运行，输入的参数分别为x、y、z三个轴上的速度值
//Control the movement of the car. The input parameters are the speed values on
the x, y, and z axes.
void Motion_Car_Control(int16_t V_x, int16_t V_y, int16_t V_z)
float robot_APB = Motion_Get_APB();
speed_lr = 0;
speed_fb = V_x;
```

### 第8页
```
void Human_Face_Track(int x,int w,int h)
if(!Wait_Flag)
delay_ms(1000);delay_ms(1000);delay_ms(1000);//delay 3s
Wait_Flag = 1;
return;
if(Wait_Flag && !SetTarget_Flag)
SetTarget_Flag = 1;
target_area = w*h/100;
int now_area = w*h/100;
int16_t err = 280 - x;
DEBUG_PRINT("x:%d, CENTER:%d\r\n", x, 280);
DEBUG_PRINT("err:%d\r\n", err);
```

--- 耗时: 0.8s ---

## MSPM0-手掌追踪
**页数:** 9 | **大小:** 4.3 MB

### 第1页
```
手掌追踪
1.开篇说明
本案例使用到的电机驱动板是亚博的四路电机驱动板，如果使用该驱动板，请先阅读四路电机驱动板资
料中的《电机介绍以及用法》，了解清楚自己现使用的电机参数、接线方式、供电电压。以免造成烧坏
主板或者电机的后果。
2.实验准备
轮式小车底盘、4*L520电机、12V锂电池、K230视觉模块、亚博MSPM0G3507核心板。
4个电机接口对应小车的关系如下：
M1 -> 左上电机(小车的左前轮) M3 -> 右上电机(小车的右前轮)
M2 -> 左下电机(小车的左后轮) M4 -> 右下电机(小车的右后轮)
硬件接线
接线引脚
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
A H1A
B H1B
GND GND
M1 M1+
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
//Select whether the car moves forward autonomously after initialization is
completed, 0 for no, 1 for yes (used in autonomous avoidance cases)
int Car_Auto_Drive = 0;
int main(void)
```

### 第4页
```
MOTOR_TYPE：用于设置使用的电机类型，根据自己现使用的电机对照着注释修改对应的数字。
color_mode：要运行视觉巡线案例的时候使用1，如果是颜色跟踪案例的时候使用2
Car_Auto_Drive：控制小车在初始化后自动前进，默认为0，不自动前进。只有使用自主避让案例的时候
需要开启
USART_Init：系统、串口的初始化函数。
Set_Motor：与四路电机驱动板通信，设置电机相关参数
Pto_Loop：持续处理接收到的K230的消息。
yb_protocol.c
* @Brief: 数据分析 Data analysis
* @Note:
* @Parm: 传入接受到的一个数据帧和长度 Pass in a received data frame and length
* @Retval:
```

### 第5页
```
uint8_t pto_len = values[0];
uint8_t pto_id = values[1];
ParseCommonFields(pto_id,data_buf,pto_len,field_index,data_index,values,msgs);
//获取数据函数 Get data function
void ParseCommonFields(
int func_index, // 功能索引（对应func_table中的位置） Function index
(corresponding to the position in func_table)
uint8_t *data_buf, // 原始数据缓冲区 Raw data buffer
uint8_t num, // 数据总长度（含头尾） Total length of data (including
head and tail)
uint8_t *field_index, // 字段分隔符位置数组（逗号的位置） Array of field
separator positions (positions of commas)
```

### 第6页
```
将接收到的符合协议的数据进行解析，获取数据中的功能ID号、携带的数据信息，并执行对应功能
的处理函数。本工程使用元数据解析的方法。核心思想是将协议格式的描述（字段位置、类型等）与解
析逻辑分离，通过数据结构（如结构体数组）定义协议格式，解析函数根据这些描述自动处理数据。
协议中含有不同类型的数据也可以解析出来，想了解实现细节可以自行研究，不作过多的解答。此
函数已适配了本店所有的K230通讯协议，不用完全理解也可以正常使用。
bsp_motor_iic.c
//只能控制带编码器类型的电机 Can only control motors with encoders
//传入参数:4个电机的速度 Input parameters: speed of 4 motors
void control_speed(int16_t m1,int16_t m2 ,int16_t m3,int16_t m4)
static uint8_t speed[8];
speed[0] = (m1>>8)&0xff;
speed[1] = (m1)&0xff;
```

### 第7页
```
control_speed：控制电机的速度。它将传入的四个电机速度值拆分成高低字节，然后通过I2C协议发
送给电机控制器来设置电机的速度。
control_pwm：控制电机的PWM（脉宽调制）值。它将传入的四个电机的PWM值拆分成高低字节，通
过I2C协议发送给电机控制器来控制电机的转速和方向。
app_motor.c
//控制小车运行，输入的参数分别为x、y、z三个轴上的速度值
//Control the movement of the car. The input parameters are the speed values on
the x, y, and z axes.
void Motion_Car_Control(int16_t V_x, int16_t V_y, int16_t V_z)
float robot_APB = Motion_Get_APB();
speed_lr = 0;
speed_fb = V_x;
```

### 第8页
```
void Hand_Track(int x,int w,int h)
if(!Wait_Flag)
delay_ms(1000);delay_ms(1000);delay_ms(1000);//delay 3s
Wait_Flag = 1;
return;
if(Wait_Flag && !SetTarget_Flag)
SetTarget_Flag = 1;
target_area = w*h/100;
DEBUG_PRINT("target_area:%d\r\n",target_area);
int now_area = w*h/100;
int16_t err = 240 - x;
DEBUG_PRINT("x:%d, CENTER:%d\r\n", x, 240);
```

--- 耗时: 0.8s ---

## MSPM0-机器码追踪
**页数:** 9 | **大小:** 4.2 MB

### 第1页
```
机器码追踪
1.开篇说明
本案例使用到的电机驱动板是亚博的四路电机驱动板，如果使用该驱动板，请先阅读四路电机驱动板资
料中的《电机介绍以及用法》，了解清楚自己现使用的电机参数、接线方式、供电电压。以免造成烧坏
主板或者电机的后果。
2.实验准备
轮式小车底盘、4*L520电机、12V锂电池、K230视觉模块、亚博MSPM0G3507核心板。
4个电机接口对应小车的关系如下：
M1 -> 左上电机(小车的左前轮) M3 -> 右上电机(小车的右前轮)
M2 -> 左下电机(小车的左后轮) M4 -> 右下电机(小车的右后轮)
硬件接线
接线引脚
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
A H1A
B H1B
GND GND
M1 M1+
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
//Select whether the car moves forward autonomously after initialization is
completed, 0 for no, 1 for yes (used in autonomous avoidance cases)
int Car_Auto_Drive = 0;
int main(void)
```

### 第4页
```
MOTOR_TYPE：用于设置使用的电机类型，根据自己现使用的电机对照着注释修改对应的数字。
color_mode：要运行视觉巡线案例的时候使用1，如果是颜色跟踪案例的时候使用2
Car_Auto_Drive：控制小车在初始化后自动前进，默认为0，不自动前进。只有使用自主避让案例的时候
需要开启
USART_Init：系统、串口的初始化函数。
Set_Motor：与四路电机驱动板通信，设置电机相关参数
Pto_Loop：持续处理接收到的K230的消息。
yb_protocol.c
* @Brief: 数据分析 Data analysis
* @Note:
* @Parm: 传入接受到的一个数据帧和长度 Pass in a received data frame and length
* @Retval:
```

### 第5页
```
uint8_t pto_len = values[0];
uint8_t pto_id = values[1];
ParseCommonFields(pto_id,data_buf,pto_len,field_index,data_index,values,msgs);
//获取数据函数 Get data function
void ParseCommonFields(
int func_index, // 功能索引（对应func_table中的位置） Function index
(corresponding to the position in func_table)
uint8_t *data_buf, // 原始数据缓冲区 Raw data buffer
uint8_t num, // 数据总长度（含头尾） Total length of data (including
head and tail)
uint8_t *field_index, // 字段分隔符位置数组（逗号的位置） Array of field
separator positions (positions of commas)
```

### 第6页
```
将接收到的符合协议的数据进行解析，获取数据中的功能ID号、携带的数据信息，并执行对应功能
的处理函数。本工程使用元数据解析的方法。核心思想是将协议格式的描述（字段位置、类型等）与解
析逻辑分离，通过数据结构（如结构体数组）定义协议格式，解析函数根据这些描述自动处理数据。
协议中含有不同类型的数据也可以解析出来，想了解实现细节可以自行研究，不作过多的解答。此
函数已适配了本店所有的K230通讯协议，不用完全理解也可以正常使用。
bsp_motor_iic.c
//只能控制带编码器类型的电机 Can only control motors with encoders
//传入参数:4个电机的速度 Input parameters: speed of 4 motors
void control_speed(int16_t m1,int16_t m2 ,int16_t m3,int16_t m4)
static uint8_t speed[8];
speed[0] = (m1>>8)&0xff;
speed[1] = (m1)&0xff;
```

### 第7页
```
control_speed：控制电机的速度。它将传入的四个电机速度值拆分成高低字节，然后通过I2C协议发
送给电机控制器来设置电机的速度。
control_pwm：控制电机的PWM（脉宽调制）值。它将传入的四个电机的PWM值拆分成高低字节，通
过I2C协议发送给电机控制器来控制电机的转速和方向。
app_motor.c
//控制小车运行，输入的参数分别为x、y、z三个轴上的速度值
//Control the movement of the car. The input parameters are the speed values on
the x, y, and z axes.
void Motion_Car_Control(int16_t V_x, int16_t V_y, int16_t V_z)
float robot_APB = Motion_Get_APB();
speed_lr = 0;
speed_fb = V_x;
```

### 第8页
```
void AprilTag_Track(int x,int w,int h)
if(!Wait_Flag)
delay_ms(1000);delay_ms(1000);delay_ms(1000);//delay 3s
Wait_Flag = 1;
return;
if(Wait_Flag && !SetTarget_Flag)
SetTarget_Flag = 1;
target_area = w*h/100;
int now_area = w*h/100;
int16_t err = 200 - x;
DEBUG_PRINT("x:%d, CENTER:%d\r\n", x, 200);
DEBUG_PRINT("err:%d\r\n", err);
```

--- 耗时: 0.8s ---

## MSPM0-注视方向跟随
**页数:** 9 | **大小:** 4.4 MB

### 第1页
```
注视方向跟随
1.开篇说明
本案例使用到的电机驱动板是亚博的四路电机驱动板，如果使用该驱动板，请先阅读四路电机驱动板资
料中的《电机介绍以及用法》，了解清楚自己现使用的电机参数、接线方式、供电电压。以免造成烧坏
主板或者电机的后果。
2.实验准备
轮式小车底盘、4*L520电机、12V锂电池、K230视觉模块、亚博MSPM0G3507核心板。
4个电机接口对应小车的关系如下：
M1 -> 左上电机(小车的左前轮) M3 -> 右上电机(小车的右前轮)
M2 -> 左下电机(小车的左后轮) M4 -> 右下电机(小车的右后轮)
硬件接线
接线引脚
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
A H1A
B H1B
GND GND
M1 M1+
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
int Car_Auto_Drive = 0;
int main(void)
USART_Init();
//使能DMA通道，用于加快与四路电机驱动板串口的通讯 Enable DMA channel to speed up
```

### 第4页
```
Set_Motor：与四路电机驱动板通信，设置电机相关参数
Pto_Loop：持续处理接收到的K230的消息。
yb_protocol.c
* @Brief: 数据分析 Data analysis
* @Note:
* @Parm: 传入接受到的一个数据帧和长度 Pass in a received data frame and length
* @Retval:
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
//校验头尾 Check head and tail
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
```

### 第5页
```
//获取数据函数 Get data function
void ParseCommonFields(
int func_index, // 功能索引（对应func_table中的位置） Function index
(corresponding to the position in func_table)
uint8_t *data_buf, // 原始数据缓冲区 Raw data buffer
uint8_t num, // 数据总长度（含头尾） Total length of data (including
head and tail)
uint8_t *field_index, // 字段分隔符位置数组（逗号的位置） Array of field
separator positions (positions of commas)
uint8_t data_index, // 总字段数（如数据有6个字段） Total number of fields
(if the data has 6 fields)
int* values, // 存储整数字段的数组 Array to store integer fields
```

### 第6页
```
//只能控制带编码器类型的电机 Can only control motors with encoders
//传入参数:4个电机的速度 Input parameters: speed of 4 motors
void control_speed(int16_t m1,int16_t m2 ,int16_t m3,int16_t m4)
static uint8_t speed[8];
speed[0] = (m1>>8)&0xff;
speed[1] = (m1)&0xff;
speed[2] = (m2>>8)&0xff;
speed[3] = (m2)&0xff;
speed[4] = (m3>>8)&0xff;
speed[5] = (m3)&0xff;
speed[6] = (m4>>8)&0xff;
speed[7] = (m4)&0xff;
```

### 第7页
```
//控制小车运行，输入的参数分别为x、y、z三个轴上的速度值
//Control the movement of the car. The input parameters are the speed values on
the x, y, and z axes.
void Motion_Car_Control(int16_t V_x, int16_t V_y, int16_t V_z)
float robot_APB = Motion_Get_APB();
speed_lr = 0;
speed_fb = V_x;
speed_spin = (V_z / 1000.0f) * robot_APB;
if (V_x == 0 && V_y == 0 && V_z == 0)
control_pwm(0,0,0,0);
return;
speed_L1_setup = speed_fb - speed_spin;
```

### 第8页
```
// 边界检查：禁止任何越界方向的转向 Boundary check: any turn in the out-of-bounds
direction is prohibited
bool allow_motion = true; // 默认允许运动 Movement is allowed by default
if (x_start < 270 && err < 0) {
// 左边界且需要向右转 → 禁止 Left boundary and need to turn right → No
DEBUG_PRINT("STOP: x_start=%d < 270, err=%d (no right turn)\r\n",
x_start, err);
allow_motion = false;
else if (x_start > 400 && err > 0) {
// 右边界且需要向左转 → 禁止 Right boundary and need to turn left → No
DEBUG_PRINT("STOP: x_start=%d > 400, err=%d (no left turn)\r\n", x_start,
err);
```

--- 耗时: 0.8s ---

## MSPM0-目标追踪
**页数:** 9 | **大小:** 4.3 MB

### 第1页
```
目标追踪
1.开篇说明
本案例使用到的电机驱动板是亚博的四路电机驱动板，如果使用该驱动板，请先阅读四路电机驱动板资
料中的《电机介绍以及用法》，了解清楚自己现使用的电机参数、接线方式、供电电压。以免造成烧坏
主板或者电机的后果。
2.实验准备
轮式小车底盘、4*L520电机、12V锂电池、K230视觉模块、亚博MSPM0G3507核心板。
4个电机接口对应小车的关系如下：
M1 -> 左上电机(小车的左前轮) M3 -> 右上电机(小车的右前轮)
M2 -> 左下电机(小车的左后轮) M4 -> 右下电机(小车的右后轮)
硬件接线
接线引脚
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
A H1A
B H1B
GND GND
M1 M1+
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
//选择是否在初始化完成后，小车自主向前走，0为否，1为是(自主避让案例使用)
//Select whether the car moves forward autonomously after initialization is
completed, 0 for no, 1 for yes (used in autonomous avoidance cases)
int Car_Auto_Drive = 0;
```

### 第4页
```
//设置电机类型 Set motor type
Set_Motor(MOTOR_TYPE);
if(Car_Auto_Drive)//K230上电初始化需要时间，等待初始化完成之后再开始前进。 It takes
time for K230 to power on and initialize. Wait until the initialization is
complete before moving forward.
delay_ms(1000);delay_ms(1000);delay_ms(1000);delay_ms(1000);delay_ms(1000);delay_
ms(1000);delay_ms(1000);delay_ms(1000);delay_ms(1000);delay_ms(1000);
printf("Init Succeed\r\n");
while(1)
Pto_Loop();
delay_ms(10);
MOTOR_TYPE：用于设置使用的电机类型，根据自己现使用的电机对照着注释修改对应的数字。
```

### 第5页
```
uint8_t field_index[PTO_BUF_LEN_MAX] = {0};
int i = 0;
int values[PTO_BUF_LEN_MAX] = {0};
char msgs[][PTO_BUF_LEN_MAX] = {0};
//分割字段 Split Field
for (i = 1; i < num-1; i++)
if (data_buf[i] == ',')
data_buf[i] = 0;
field_index[data_index] = i;
data_index++;
//解析长度与功能ID Parsing length and function ID
for (i = 0; i < 2; i++)
```

### 第6页
```
uint8_t pos = meta->pos;
if (meta->type == FIELD_STRING) {
int start = field_index[pos] + 1;
int end = (pos+1 < data_index) ? field_index[pos+1] : (num-1);
int len = end - start;
len = (len < PTO_BUF_LEN_MAX-1) ? len : PTO_BUF_LEN_MAX-1;
memcpy(msgs[i], data_buf+start, len);
msgs[i][len] = '\0';
} else {
values[pos] = Pto_Char_To_Int((char*)data_buf + field_index[pos] +1);
desc->handler(values, msgs);
将接收到的符合协议的数据进行解析，获取数据中的功能ID号、携带的数据信息，并执行对应功能
```

### 第7页
```
static uint8_t pwm[8];
pwm[0] = (m1>>8)&0xff;
pwm[1] = (m1)&0xff;
pwm[2] = (m2>>8)&0xff;
pwm[3] = (m2)&0xff;
pwm[4] = (m3>>8)&0xff;
pwm[5] = (m3)&0xff;
pwm[6] = (m4>>8)&0xff;
pwm[7] = (m4)&0xff;
i2cWrite(Motor_model_ADDR,PWM_Control_REG,8,pwm);
control_speed：控制电机的速度。它将传入的四个电机速度值拆分成高低字节，然后通过I2C协议发
送给电机控制器来设置电机的速度。
```

### 第8页
```
if (speed_R2_setup < -1000) speed_R2_setup = -1000;
//DEBUG_PRINT("L1:%d, L2:%d, L3:%d,
L4:%d\r\n",speed_L1_setup,speed_L2_setup,speed_R1_setup,speed_R2_setup);
//DEBUG_PRINT("\r\n");
if(PWM_Car_Flag)//如果小车是无编码器类型的，就直接控制pwm，否则控制速度 If the car is
encoderless, it controls PWM directly, otherwise it controls the speed
control_pwm(speed_L1_setup, speed_L2_setup, speed_R1_setup,
speed_R2_setup);
else
control_speed(speed_L1_setup, speed_L2_setup, speed_R1_setup,
speed_R2_setup);
void Target_Track(int x)
```

--- 耗时: 0.7s ---

## MSPM0-自主避让
**页数:** 9 | **大小:** 14.6 MB

### 第1页
```
自主避让
1.开篇说明
本案例使用到的电机驱动板是亚博的四路电机驱动板，如果使用该驱动板，请先阅读四路电机驱动板资
料中的《电机介绍以及用法》，了解清楚自己现使用的电机参数、接线方式、供电电压。以免造成烧坏
主板或者电机的后果。
2.实验准备
轮式小车底盘、4*L520电机、12V锂电池、K230视觉模块、亚博MSPM0G3507核心板。
4个电机接口对应小车的关系如下：
M1 -> 左上电机(小车的左前轮) M3 -> 右上电机(小车的右前轮)
M2 -> 左下电机(小车的左后轮) M4 -> 右下电机(小车的右后轮)
硬件接线
接线引脚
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
A H1A
B H1B
GND GND
M1 M1+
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
int Car_Auto_Drive = 0;
int main(void)
USART_Init();
//使能DMA通道，用于加快与四路电机驱动板串口的通讯 Enable DMA channel to speed up
```

### 第4页
```
Set_Motor：与四路电机驱动板通信，设置电机相关参数
Pto_Loop：持续处理接收到的K230的消息。
yb_protocol.c
* @Brief: 数据分析 Data analysis
* @Note:
* @Parm: 传入接受到的一个数据帧和长度 Pass in a received data frame and length
* @Retval:
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
//校验头尾 Check head and tail
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
```

### 第5页
```
//获取数据函数 Get data function
void ParseCommonFields(
int func_index, // 功能索引（对应func_table中的位置） Function index
(corresponding to the position in func_table)
uint8_t *data_buf, // 原始数据缓冲区 Raw data buffer
uint8_t num, // 数据总长度（含头尾） Total length of data (including
head and tail)
uint8_t *field_index, // 字段分隔符位置数组（逗号的位置） Array of field
separator positions (positions of commas)
uint8_t data_index, // 总字段数（如数据有6个字段） Total number of fields
(if the data has 6 fields)
int* values, // 存储整数字段的数组 Array to store integer fields
```

### 第6页
```
//只能控制带编码器类型的电机 Can only control motors with encoders
//传入参数:4个电机的速度 Input parameters: speed of 4 motors
void control_speed(int16_t m1,int16_t m2 ,int16_t m3,int16_t m4)
static uint8_t speed[8];
speed[0] = (m1>>8)&0xff;
speed[1] = (m1)&0xff;
speed[2] = (m2>>8)&0xff;
speed[3] = (m2)&0xff;
speed[4] = (m3>>8)&0xff;
speed[5] = (m3)&0xff;
speed[6] = (m4>>8)&0xff;
speed[7] = (m4)&0xff;
```

### 第7页
```
//控制小车运行，输入的参数分别为x、y、z三个轴上的速度值
//Control the movement of the car. The input parameters are the speed values on
the x, y, and z axes.
void Motion_Car_Control(int16_t V_x, int16_t V_y, int16_t V_z)
float robot_APB = Motion_Get_APB();
speed_lr = 0;
speed_fb = V_x;
speed_spin = (V_z / 1000.0f) * robot_APB;
if (V_x == 0 && V_y == 0 && V_z == 0)
control_pwm(0,0,0,0);
return;
speed_L1_setup = speed_fb - speed_spin;
```

### 第8页
```
Motion_Car_Control(0, 0, 0);
delay_ms(100);
Motion_Car_Control：用于控制小车的函数，输入的参数值会用于控制带编码器电机的速度，无编码器
电机则会控制pwm值。
Autonomous_Avoid：当识别到障碍物并且靠近到面积大于设定的target_area时，小车就会停止。
5.实验现象
打开电源开关，等待数秒，系统初始化完成后小车会自行向前，如果识别到障碍物，并且比较靠近
的时候，小车就会自己停下。
障碍物雪糕桶：
```

--- 耗时: 0.7s ---

## MSPM0-视觉巡线
**页数:** 9 | **大小:** 4.8 MB

### 第1页
```
视觉巡线
1.开篇说明
本案例使用到的电机驱动板是亚博的四路电机驱动板，如果使用该驱动板，请先阅读四路电机驱动板资
料中的《电机介绍以及用法》，了解清楚自己现使用的电机参数、接线方式、供电电压。以免造成烧坏
主板或者电机的后果。
2.实验准备
轮式小车底盘、4*L520电机、12V锂电池、K230视觉模块、亚博MSPM0G3507核心板。
4个电机接口对应小车的关系如下：
M1 -> 左上电机(小车的左前轮) M3 -> 右上电机(小车的右前轮)
M2 -> 左下电机(小车的左后轮) M4 -> 右下电机(小车的右后轮)
硬件接线
接线引脚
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
A H1A
B H1B
GND GND
M1 M1+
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
main.c
#define MOTOR_TYPE 5 //1:520电机 2:310电机 3:测速码盘TT电机 4:TT直流减速电机 5:L型520
//1:520 motor 2:310 motor 3:speed code disc TT motor 4:TT
DC reduction motor 5:L type 520 motor
```

### 第4页
```
//开启与K230串口通信的中断 Enable interrupts for communication with the K230
serial port
NVIC_ClearPendingIRQ(UART_3_INST_INT_IRQN);
NVIC_EnableIRQ(UART_3_INST_INT_IRQN);
//设置电机类型 Set motor type
Set_Motor(MOTOR_TYPE);
if(Car_Auto_Drive)//K230上电初始化需要时间，等待初始化完成之后再开始前进。 It takes
time for K230 to power on and initialize. Wait until the initialization is
complete before moving forward.
delay_ms(1000);delay_ms(1000);delay_ms(1000);delay_ms(1000);delay_ms(1000);delay_
ms(1000);delay_ms(1000);delay_ms(1000);delay_ms(1000);delay_ms(1000);
printf("Init Succeed\r\n");
```

### 第5页
```
//DEBUG_PRINT("pto error:pto_head=0x%02x , pto_tail=0x%02x\n", pto_head,
pto_tail);
return;
uint8_t data_index = 1;
uint8_t field_index[PTO_BUF_LEN_MAX] = {0};
int i = 0;
int values[PTO_BUF_LEN_MAX] = {0};
char msgs[][PTO_BUF_LEN_MAX] = {0};
//分割字段 Split Field
for (i = 1; i < num-1; i++)
if (data_buf[i] == ',')
data_buf[i] = 0;
```

### 第6页
```
return;
for (int i = 0; i < desc->field_count; i++)
const FieldMeta* meta = &desc->fields[i];
uint8_t pos = meta->pos;
if (meta->type == FIELD_STRING) {
int start = field_index[pos] + 1;
int end = (pos+1 < data_index) ? field_index[pos+1] : (num-1);
int len = end - start;
len = (len < PTO_BUF_LEN_MAX-1) ? len : PTO_BUF_LEN_MAX-1;
memcpy(msgs[i], data_buf+start, len);
msgs[i][len] = '\0';
} else {
```

### 第7页
```
//控制带编码器类型的电机 Control the motor with encoder type
//传入参数:4个电机的pwm PWM of 4 motors
//此函数可以结合实时编码器的数据，来实现control_speed的功能 This function can combine
the data of real-time encoder to realize the function of control_speed
void control_pwm(int16_t m1,int16_t m2 ,int16_t m3,int16_t m4)
static uint8_t pwm[8];
pwm[0] = (m1>>8)&0xff;
pwm[1] = (m1)&0xff;
pwm[2] = (m2>>8)&0xff;
pwm[3] = (m2)&0xff;
pwm[4] = (m3>>8)&0xff;
pwm[5] = (m3)&0xff;
```

### 第8页
```
if (speed_L1_setup < -1000) speed_L1_setup = -1000;
if (speed_L2_setup > 1000) speed_L2_setup = 1000;
if (speed_L2_setup < -1000) speed_L2_setup = -1000;
if (speed_R1_setup > 1000) speed_R1_setup = 1000;
if (speed_R1_setup < -1000) speed_R1_setup = -1000;
if (speed_R2_setup > 1000) speed_R2_setup = 1000;
if (speed_R2_setup < -1000) speed_R2_setup = -1000;
//DEBUG_PRINT("L1:%d, L2:%d, L3:%d,
L4:%d\r\n",speed_L1_setup,speed_L2_setup,speed_R1_setup,speed_R2_setup);
//DEBUG_PRINT("\r\n");
if(PWM_Car_Flag)//如果小车是无编码器类型的，就直接控制pwm，否则控制速度 If the car is
encoderless, it controls PWM directly, otherwise it controls the speed
```

--- 耗时: 0.8s ---

## MSPM0-路标识别
**页数:** 13 | **大小:** 4.5 MB

### 第1页
```
路标识别
1.开篇说明
本案例使用到的电机驱动板是亚博的四路电机驱动板，如果使用该驱动板，请先阅读四路电机驱动板资
料中的《电机介绍以及用法》，了解清楚自己现使用的电机参数、接线方式、供电电压。以免造成烧坏
主板或者电机的后果。
2.实验准备
轮式小车底盘、4*L520电机、12V锂电池、K230视觉模块、亚博MSPM0G3507核心板。
4个电机接口对应小车的关系如下：
M1 -> 左上电机(小车的左前轮) M3 -> 右上电机(小车的右前轮)
M2 -> 左下电机(小车的左后轮) M4 -> 右下电机(小车的右后轮)
硬件接线
接线引脚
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
A H1A
B H1B
GND GND
M1 M1+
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
int main(void)
USART_Init();
//使能DMA通道，用于加快与四路电机驱动板串口的通讯 Enable DMA channel to speed up
communication with the serial port of the four-way motor driver board
```

### 第4页
```
Pto_Loop：持续处理接收到的K230的消息。
yb_protocol.c
* @Brief: 数据分析 Data analysis
* @Note:
* @Parm: 传入接受到的一个数据帧和长度 Pass in a received data frame and length
* @Retval:
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num)
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
//校验头尾 Check head and tail
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
//DEBUG_PRINT("pto error:pto_head=0x%02x , pto_tail=0x%02x\n", pto_head,
```

### 第5页
```
void ParseCommonFields(
int func_index, // 功能索引（对应func_table中的位置） Function index
(corresponding to the position in func_table)
uint8_t *data_buf, // 原始数据缓冲区 Raw data buffer
uint8_t num, // 数据总长度（含头尾） Total length of data (including
head and tail)
uint8_t *field_index, // 字段分隔符位置数组（逗号的位置） Array of field
separator positions (positions of commas)
uint8_t data_index, // 总字段数（如数据有6个字段） Total number of fields
(if the data has 6 fields)
int* values, // 存储整数字段的数组 Array to store integer fields
char msgs[][PTO_BUF_LEN_MAX] // 存储字符串的指针数组 Array of pointers to
```

### 第6页
```
//传入参数:4个电机的速度 Input parameters: speed of 4 motors
void control_speed(int16_t m1,int16_t m2 ,int16_t m3,int16_t m4)
static uint8_t speed[8];
speed[0] = (m1>>8)&0xff;
speed[1] = (m1)&0xff;
speed[2] = (m2>>8)&0xff;
speed[3] = (m2)&0xff;
speed[4] = (m3>>8)&0xff;
speed[5] = (m3)&0xff;
speed[6] = (m4>>8)&0xff;
speed[7] = (m4)&0xff;
i2cWrite(Motor_model_ADDR,SPEED_Control_REG,8,speed);
```

### 第7页
```
//Control the movement of the car. The input parameters are the speed values on
the x, y, and z axes.
void Motion_Car_Control(int16_t V_x, int16_t V_y, int16_t V_z)
float robot_APB = Motion_Get_APB();
speed_lr = 0;
speed_fb = V_x;
speed_spin = (V_z / 1000.0f) * robot_APB;
if (V_x == 0 && V_y == 0 && V_z == 0)
control_pwm(0,0,0,0);
return;
speed_L1_setup = speed_fb - speed_spin;
speed_L2_setup = speed_fb - speed_spin;
```

### 第8页
```
Motion_Car_Control(200,0,-300);
delay_ms(1000);
delay_ms(1000);
else if (strcmp(msg, "speed_limit")==0)
DEBUG_PRINT("speed limit!\r\n");
Motion_Car_Control(100,0,0);
delay_ms(1000);
delay_ms(1000);
else if (strcmp(msg, "stop")==0)
DEBUG_PRINT("stop!\r\n");
Motion_Car_Control(0,0,0);
delay_ms(1000);
```

--- 耗时: 0.8s ---

## MSPM0-车牌追踪
**页数:** 9 | **大小:** 4.4 MB

### 第1页
```
车牌追踪
1.开篇说明
本案例使用到的电机驱动板是亚博的四路电机驱动板，如果使用该驱动板，请先阅读四路电机驱动板资
料中的《电机介绍以及用法》，了解清楚自己现使用的电机参数、接线方式、供电电压。以免造成烧坏
主板或者电机的后果。
2.实验准备
轮式小车底盘、4*L520电机、12V锂电池、K230视觉模块、亚博MSPM0G3507核心板。
4个电机接口对应小车的关系如下：
M1 -> 左上电机(小车的左前轮) M3 -> 右上电机(小车的右前轮)
M2 -> 左下电机(小车的左后轮) M4 -> 右下电机(小车的右后轮)
硬件接线
接线引脚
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
A H1A
B H1B
GND GND
M1 M1+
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
//Select whether the car moves forward autonomously after initialization is
completed, 0 for no, 1 for yes (used in autonomous avoidance cases)
int Car_Auto_Drive = 0;
int main(void)
```

### 第4页
```
MOTOR_TYPE：用于设置使用的电机类型，根据自己现使用的电机对照着注释修改对应的数字。
color_mode：要运行视觉巡线案例的时候使用1，如果是颜色跟踪案例的时候使用2
Car_Auto_Drive：控制小车在初始化后自动前进，默认为0，不自动前进。只有使用自主避让案例的时候
需要开启
USART_Init：系统、串口的初始化函数。
Set_Motor：与四路电机驱动板通信，设置电机相关参数
Pto_Loop：持续处理接收到的K230的消息。
yb_protocol.c
* @Brief: 数据分析 Data analysis
* @Note:
* @Parm: 传入接受到的一个数据帧和长度 Pass in a received data frame and length
* @Retval:
```

### 第5页
```
uint8_t pto_len = values[0];
uint8_t pto_id = values[1];
ParseCommonFields(pto_id,data_buf,pto_len,field_index,data_index,values,msgs);
//获取数据函数 Get data function
void ParseCommonFields(
int func_index, // 功能索引（对应func_table中的位置） Function index
(corresponding to the position in func_table)
uint8_t *data_buf, // 原始数据缓冲区 Raw data buffer
uint8_t num, // 数据总长度（含头尾） Total length of data (including
head and tail)
uint8_t *field_index, // 字段分隔符位置数组（逗号的位置） Array of field
separator positions (positions of commas)
```

### 第6页
```
将接收到的符合协议的数据进行解析，获取数据中的功能ID号、携带的数据信息，并执行对应功能
的处理函数。本工程使用元数据解析的方法。核心思想是将协议格式的描述（字段位置、类型等）与解
析逻辑分离，通过数据结构（如结构体数组）定义协议格式，解析函数根据这些描述自动处理数据。
协议中含有不同类型的数据也可以解析出来，想了解实现细节可以自行研究，不作过多的解答。此
函数已适配了本店所有的K230通讯协议，不用完全理解也可以正常使用。
bsp_motor_iic.c
//只能控制带编码器类型的电机 Can only control motors with encoders
//传入参数:4个电机的速度 Input parameters: speed of 4 motors
void control_speed(int16_t m1,int16_t m2 ,int16_t m3,int16_t m4)
static uint8_t speed[8];
speed[0] = (m1>>8)&0xff;
speed[1] = (m1)&0xff;
```

### 第7页
```
control_speed：控制电机的速度。它将传入的四个电机速度值拆分成高低字节，然后通过I2C协议发
送给电机控制器来设置电机的速度。
control_pwm：控制电机的PWM（脉宽调制）值。它将传入的四个电机的PWM值拆分成高低字节，通
过I2C协议发送给电机控制器来控制电机的转速和方向。
app_motor.c
//控制小车运行，输入的参数分别为x、y、z三个轴上的速度值
//Control the movement of the car. The input parameters are the speed values on
the x, y, and z axes.
void Motion_Car_Control(int16_t V_x, int16_t V_y, int16_t V_z)
float robot_APB = Motion_Get_APB();
speed_lr = 0;
speed_fb = V_x;
```

### 第8页
```
void Licence_Track(int x1,int y1,int x2,int y2,int x3)
if(!Wait_Flag)
delay_ms(1000);delay_ms(1000);delay_ms(1000);//delay 3s
Wait_Flag = 1;
return;
if(Wait_Flag && !SetTarget_Flag)
SetTarget_Flag = 1;
target_area = (x3-x1)*(y2-y1)/100;
int now_area = (x3-x1)*(y2-y1)/100;
int16_t err = 240 - x1;
DEBUG_PRINT("x1:%d, CENTER:%d\r\n", x1, 240);
DEBUG_PRINT("err:%d\r\n", err);
```

--- 耗时: 0.8s ---

## MSPM0-颜色反应
**页数:** 7 | **大小:** 3.0 MB

### 第1页
```
颜色反应
1.开篇说明
本案例使用的是亚博14灯珠 RGB灯条模块，没有使用到电机，RGB灯条不在套餐内，需要自行另外购
2.实验准备
K230视觉模块、亚博MSPM0G3507核心板、14灯珠 RGB灯条。
硬件接线
接线引脚
14灯珠 RGB灯条 亚博MSPM0G3507
5V 5V
GND GND
LED PA18
```

### 第2页
```
K230 亚博MSPM0G3507
5V 5V
GND GND
TXD PA25
RXD PA26
3.实验操作
1.按照教程的硬件接线说明进行接线。
2.给MSPM0G3507烧录ProtocolHub工程
3.将Color_Reaction.py放置于K230的sdcard根目录下，并重命名为main.py，然后reset或者重新上电。
如果不清楚K230如何烧入程序，请先看K230的快速入门章节教程。
4.掰动K230模块支架到合适的角度，接上电源，放一个色彩比较鲜艳的物体在K230相机前面。
5.当K230初始化成功后，会开始识别设定好的颜色，同时RGB灯条也会变成对应的颜色。
```

### 第3页
```
USART_Init();
//使能DMA通道，用于加快与四路电机驱动板串口的通讯 Enable DMA channel to speed up
communication with the serial port of the four-way motor driver board
NVIC_ClearPendingIRQ(UART_1_INST_INT_IRQN);
DL_DMA_enableChannel(DMA, DMA_CH0_CHAN_ID);
NVIC_EnableIRQ(UART_1_INST_INT_IRQN);
//开启与K230串口通信的中断 Enable interrupts for communication with the K230
serial port
NVIC_ClearPendingIRQ(UART_3_INST_INT_IRQN);
NVIC_EnableIRQ(UART_3_INST_INT_IRQN);
//设置电机类型 Set motor type
Set_Motor(MOTOR_TYPE);
```

### 第4页
```
uint8_t pto_head = data_buf[0];
uint8_t pto_tail = data_buf[num-1];
//校验头尾 Check head and tail
if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL))
//DEBUG_PRINT("pto error:pto_head=0x%02x , pto_tail=0x%02x\n", pto_head,
pto_tail);
return;
uint8_t data_index = 1;
uint8_t field_index[PTO_BUF_LEN_MAX] = {0};
int i = 0;
int values[PTO_BUF_LEN_MAX] = {0};
char msgs[][PTO_BUF_LEN_MAX] = {0};
```

### 第5页
```
const FuncDesc* desc = &func_table[func_index-1];
if(func_index != desc->id)
DEBUG_PRINT("Unsupported protocol ID: %d, Chosen ID:%d\n",
func_index,desc->id);
return;
for (int i = 0; i < desc->field_count; i++)
const FieldMeta* meta = &desc->fields[i];
uint8_t pos = meta->pos;
if (meta->type == FIELD_STRING) {
int start = field_index[pos] + 1;
int end = (pos+1 < data_index) ? field_index[pos+1] : (num-1);
int len = end - start;
```

### 第6页
```
delay_ms(1000);
else if (strcmp(msg, "BLUE")==0)
DEBUG_PRINT("BLUE!\r\n");
RGB_Set_Color(255,0,0,255);
RGB_Update();
delay_ms(1000);
else {
DEBUG_PRINT("Unknown Color: %s\n", msg);
Color_Rec：收到来自K230的数据后，查看字符串内容是否是红、绿或蓝，如果是的话就设置RGB灯条
的颜色。
5.实验现象
打开电源开关，等待系统初始化完成后，屏幕会显示摄像头画面，并且会框起识别到的颜色，如果
```

*(第7页: 图片/无文字)*

--- 耗时: 0.5s ---

## MSPM0-颜色追踪
**页数:** 9 | **大小:** 4.5 MB

### 第1页
```
颜色追踪
1.开篇说明
本案例使用到的电机驱动板是亚博的四路电机驱动板，如果使用该驱动板，请先阅读四路电机驱动板资
料中的《电机介绍以及用法》，了解清楚自己现使用的电机参数、接线方式、供电电压。以免造成烧坏
主板或者电机的后果。
2.实验准备
轮式小车底盘、4*L520电机、12V锂电池、K230视觉模块、亚博MSPM0G3507核心板。
4个电机接口对应小车的关系如下：
M1 -> 左上电机(小车的左前轮) M3 -> 右上电机(小车的右前轮)
M2 -> 左下电机(小车的左后轮) M4 -> 右下电机(小车的右后轮)
硬件接线
接线引脚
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
A H1A
B H1B
GND GND
M1 M1+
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
ColorMode color_mode = 1; //1:巡线、2:跟踪 1: Patrol, 2: Tracking
//选择是否在初始化完成后，小车自主向前走，0为否，1为是(自主避让案例使用)
//Select whether the car moves forward autonomously after initialization is
completed, 0 for no, 1 for yes (used in autonomous avoidance cases)
```

### 第4页
```
if(Car_Auto_Drive)//K230上电初始化需要时间，等待初始化完成之后再开始前进。 It takes
time for K230 to power on and initialize. Wait until the initialization is
complete before moving forward.
delay_ms(1000);delay_ms(1000);delay_ms(1000);delay_ms(1000);delay_ms(1000);delay_
ms(1000);delay_ms(1000);delay_ms(1000);delay_ms(1000);delay_ms(1000);
printf("Init Succeed\r\n");
while(1)
Pto_Loop();
delay_ms(10);
MOTOR_TYPE：用于设置使用的电机类型，根据自己现使用的电机对照着注释修改对应的数字。
color_mode：要运行视觉巡线案例的时候使用1，如果是颜色跟踪案例的时候使用2
Car_Auto_Drive：控制小车在初始化后自动前进，默认为0，不自动前进。只有使用自主避让案例的时候
```

### 第5页
```
//分割字段 Split Field
for (i = 1; i < num-1; i++)
if (data_buf[i] == ',')
data_buf[i] = 0;
field_index[data_index] = i;
data_index++;
//解析长度与功能ID Parsing length and function ID
for (i = 0; i < 2; i++)
values[i] = Pto_Char_To_Int((char*)data_buf+field_index[i]+1);
uint8_t pto_len = values[0];
uint8_t pto_id = values[1];
ParseCommonFields(pto_id,data_buf,pto_len,field_index,data_index,values,msgs);
```

### 第6页
```
int end = (pos+1 < data_index) ? field_index[pos+1] : (num-1);
int len = end - start;
len = (len < PTO_BUF_LEN_MAX-1) ? len : PTO_BUF_LEN_MAX-1;
memcpy(msgs[i], data_buf+start, len);
msgs[i][len] = '\0';
} else {
values[pos] = Pto_Char_To_Int((char*)data_buf + field_index[pos] +1);
desc->handler(values, msgs);
将接收到的符合协议的数据进行解析，获取数据中的功能ID号、携带的数据信息，并执行对应功能
的处理函数。本工程使用元数据解析的方法。核心思想是将协议格式的描述（字段位置、类型等）与解
析逻辑分离，通过数据结构（如结构体数组）定义协议格式，解析函数根据这些描述自动处理数据。
协议中含有不同类型的数据也可以解析出来，想了解实现细节可以自行研究，不作过多的解答。此
```

### 第7页
```
pwm[1] = (m1)&0xff;
pwm[2] = (m2>>8)&0xff;
pwm[3] = (m2)&0xff;
pwm[4] = (m3>>8)&0xff;
pwm[5] = (m3)&0xff;
pwm[6] = (m4>>8)&0xff;
pwm[7] = (m4)&0xff;
i2cWrite(Motor_model_ADDR,PWM_Control_REG,8,pwm);
control_speed：控制电机的速度。它将传入的四个电机速度值拆分成高低字节，然后通过I2C协议发
送给电机控制器来设置电机的速度。
control_pwm：控制电机的PWM（脉宽调制）值。它将传入的四个电机的PWM值拆分成高低字节，通
过I2C协议发送给电机控制器来控制电机的转速和方向。
```

### 第8页
```
//DEBUG_PRINT("\r\n");
if(PWM_Car_Flag)//如果小车是无编码器类型的，就直接控制pwm，否则控制速度 If the car is
encoderless, it controls PWM directly, otherwise it controls the speed
control_pwm(speed_L1_setup, speed_L2_setup, speed_R1_setup,
speed_R2_setup);
else
control_speed(speed_L1_setup, speed_L2_setup, speed_R1_setup,
speed_R2_setup);
void Color_Trace(int x,int w,int h)
if(!Wait_Flag)
delay_ms(1000);delay_ms(1000);delay_ms(1000);//delay 3s
Wait_Flag = 1;
```

--- 耗时: 0.8s ---


---

## 五、多主控通讯 - STM32-K230 通讯案例 (17个)

> 来源: `18.多主控通讯（另购）\STM32-K230\`
> 主控: STM32F103C8T6, 通信方式: UART(IO9/IO10)

### 通用接线
```
K230视觉模块      STM32F103C8T6
5V               VCC
GND              GND
TXD(IO9)         PA3 (RX)
RXD(IO10)        PA2 (TX)
```

### 1. stm32_k230颜色识别
- **K230程序**: `CanmvIDE-K230/01.color_detect.py`
- **STM32程序**: `STM32-K230/01_STM32_k230_color_detect`
- **协议ID**: 01
- **输出数据**: x(框左上角横坐标), y(纵坐标), w(宽度), h(高度)
- **解析函数**: `Pto_Data_Parse()` - 头`$`,尾`#`校验,逗号分割字段

### 2. stm32_k230条形码识别
- **协议ID**: 02
- **额外数据**: msg(识别字符串)

### 3. stm32_k230二维码识别
- **协议ID**: 03
- **额外数据**: msg(识别字符串)

### 4. stm32_k230 AprilTag码识别
- **协议ID**: 04
- **额外数据**: id(标签号), degrees(角度)

### 5. stm32_k230 DM码识别
- **协议ID**: 05
- **额外数据**: msg(内容), degrees(角度)

### 6. stm32_k230人脸检测
- **协议ID**: 06
- **输出**: x,y,w,h

### 7. stm32_k230注视方向
- **协议ID**: 07
- **输出**: start_x, start_y(眼睛起始点), end_x, end_y(视线方向)

### 8. stm32_k230人脸识别
- **协议ID**: 08
- **输出**: x,y,w,h, name(人名), score(分数0-100)
- **未注册**: name=`unknown`

### 9. stm32_k230人体检测
- **协议ID**: 09
- **输出**: x,y,w,h

### 10. stm32_k230跌倒检测
- **协议ID**: 10
- **输出**: x,y,w,h, msg(`Fall`/`NoFall`), score

### 11. stm32_k230手掌检测
- **协议ID**: 11
- **输出**: x,y,w,h

### 12. stm32_k230手势识别
- **协议ID**: 12
- **输出**: msg(`UP`/`DOWN`/`LEFT`/`RIGHT`/`MIDDLE`)

### 13. stm32_k230 OCR字符识别
- **协议ID**: 13
- **输出**: msg(识别文本)

### 14. stm32_k230物体检测
- **协议ID**: 14
- **输出**: x,y,w,h, class_id, score

### 15. stm32_k230目标跟踪
- **协议ID**: 15
- **输出**: x,y,w,h

### 16. stm32_k230自学习物体识别
- **协议ID**: 16
- **输出**: x,y,w,h, class_name, score

### 17. stm32_k230车牌识别
- **协议ID**: 17
- **输出**: 车牌号码字符串

---

## 六、K230串口通讯协议

> 来源: `18.多主控通讯（另购）\通讯协议\K230串口通讯协议.xlsx`

### 协议格式
```
$长度,例程编号,数据1,数据2,...,数据N#
```

| 字段 | 说明 |
|------|------|
| `$` | 起始符 |
| `长度` | 一帧所有字符数量 (两位) |
| `,` | 分隔符 |
| `例程编号` | 两位,对应功能ID(01-17),小于10补零 |
| `数据` | 逗号分隔的数据字段 |
| `#` | 结束符 |
| `\n` | 换行符(不计入协议内容,辅助接收判断) |

### 通用数据解析代码
```c
void Pto_Data_Parse(uint8_t *data_buf, uint8_t num) {
    // 校验头($)尾(#)
    uint8_t pto_head = data_buf[0];
    uint8_t pto_tail = data_buf[num-1];
    if (!(pto_head == PTO_HEAD && pto_tail == PTO_TAIL)) return;
    
    // 分割字段 (逗号分割)
    // fields[0]=长度, fields[1]=编号, fields[2..N]=数据
    // values[i] = Pto_Char_To_Int(...)
    
    uint8_t pto_len = values[0];  // 帧长度校验
    uint8_t pto_id = values[1];   // 功能ID
    // 根据pto_id分发处理不同功能的数据
}
```

---

## 七、拓展案例 - STM32轮式底盘 (14个)

> 来源: `19.拓展案例(另购)\STM32轮式底盘V1V2结合K230应用案例\四驱版\`
> 主控: 亚博STM32F103C8T6 + 四路电机驱动板 + 4路L520电机

### 硬件接线
```
K230视觉模块      亚博STM32F103C8T6
5V               5V
GND              GND
TXD(IO9)         PA3 (RX)
RXD(IO10)        PA2 (TX)

四路电机驱动板     亚博STM32F103C8T6
5V                5V
GND               GND
SCL(I2C)          PB10
SDA(I2C)          PB11

电机 → 四路电机驱动板:
M1(左前轮) ↔ M1+, M1-, 3V3, H1A, H1B, GND
M2(左后轮) ↔ M2+, M2-, 3V3, H2A, H2B, GND
M3(右前轮) ↔ M3+, M3-, 3V3, H3A, H3B, GND
M4(右后轮) ↔ M4+, M4-, 3V3, H4A, H4B, GND
```

### STM32工程说明 (ProtocolHub)
- **main.c** - 主程序, 定义MOTOR_TYPE(1-5对应不同电机), color_mode(1巡线/2跟踪), Car_Auto_Drive
- **yb_protocol.c** - K230协议解析(`Pto_Data_Parse`), 支持字符指令(OCR/FORWARD等)
- **i2c_motor.c** - 四路电机驱动板I2C通信(`i2cWrite`, `control_speed`, `control_pwm`)
- **app_motor.c** - 运动控制(`Motion_Car_Control`), PID追踪(`Color_Trace`, `PID_Calc`)

### 14个案例清单
| 案例 | 说明 |
|------|------|
| K230OCR字符识别动作 | 识别FORWARD/BACKWARD/LEFT/RIGHT等指令,小车执行动作 |
| K230二维码识别动作 | 识别二维码内容,执行对应动作 |
| K230人体跟随 | 识别人体坐标,控制小车跟随 |
| K230人脸追踪 | 人脸检测+追踪 |
| K230手掌追踪 | 手掌检测+追踪 |
| K230机器码追踪 | 机器码识别+追踪 |
| K230注视方向跟随 | 注视方向检测+跟随 |
| K230目标追踪 | 通用目标追踪 |
| K230自主避让 | 自主避障(需开启Car_Auto_Drive) |
| K230视觉巡线 | 颜色巡线(color_mode=1) |
| K230路标识别 | 路标+颜色追踪 |
| K230车牌追踪 | 车牌识别+追踪 |
| K230颜色反应 | 颜色检测+反应 |
| K230颜色追踪 | 颜色追踪(color_mode=2) |

### 双驱适配指南
- **四驱→双驱修改**: 降低PID值
- **电机PID参考**: 1.9, 0.2, 0.8 (通过串口设置四路电机驱动板)
- **app_motor.c PID参考**: 3, 0, 0.1
