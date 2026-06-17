# K230 项目代码分析 — API 兼容性审查

> 基于全部 580KB PDF 汇总、23640 行源码文档、18 个专题目录通读分析
> 生成日期: 2026-06-17

---

## 一、API 兼容性对照表

| 项目模块 | K230 官方 API | 我们实现的 API | 状态 |
|----------|-------------|--------------|------|
| 摄像头 | sensor.snapshot() | self.sensor.snapshot() | 正确 |
| 摄像头初始化 | Sensor.reset() -> set_framesize() -> run() | 一致 | 正确 |
| 图像显示 | Display.init() / Display.show() | 一致 | 正确 |
| 媒体管理 | MediaManager.init() / .deinit() | 一致 | 正确 |
| 模型加载 | Pipe(model_path) / AIBase(kmodel) | Pipe(model_path) | 正确 |
| 模型推理 | model.forward(img) | model.forward(img) | 正确 |
| PWM | PWM(Pin(N), freq, duty) duty 0-65535 | PWM(Pin(22), freq, duty=512) | 引脚号待确认 |
| WDT | WDT(id, timeout_ms) e.g. WDT(0, 5000) | WDT(timeout=20000) 缺id | 缺 id 参数 |
| 音频播放 WAV | PyAudio + wave.open() + stream.write() | media.media.Player | 需重写 |
| 看门狗喂狗 | wdt.feed() | wdt.feed() | 正确 |
| 系统重启 | machine.reset() | machine.reset() | 正确 |

---

## 二、已确认 Bug 清单

### Bug 1: voice.py 音频播放 API 错误（严重）

问题: 使用 from media.media import Player，但 K230 官方音频 API 是 media.pyaudio.PyAudio + media.wave。

官方正确代码（来源 程序源码/10.Media/02.play_audio.py）：
`python
from media.pyaudio import *
import media.wave as wave
from ybUtils.YbSpeaker import YbSpeaker
spk = YbSpeaker()
spk.enable()
p = PyAudio()
p.initialize(CHUNK)
MediaManager.init()
stream = p.open(format=..., channels=1, rate=16000, output=True)
stream.volume(75)
stream.write(wav_data)
`

### Bug 2: wdg.py WDT 缺少 id 参数

WDT(timeout=20000) 缺 id 参数。官方用法 WDT(0, 5000)。

---

## 三、官方源码文件索引（与本项目相关）

| 官方文件 | 路径 in 程序源码/ | 关联本项目模块 |
|---------|-------------------|--------------|
| 蜂鸣器 | 02.Basic/03.1_buzzer.py | voice.py PWM |
| 看门狗 | 02.Basic/08.wdt.py | wdg.py |
| PWM | 02.Basic/07.pwm.py | voice.py |
| 音频播放 | 10.Media/02.play_audio.py | voice.py |
| 人体检测 | 08.Body/01.person_detect.py | detector.py |
| AI通用结构 | 07.Face/01.face_detect.py | main.py 架构 |
| TCP通信 | 11.Network/03.tcp/ | 未来扩展 |
| cv_lite参考 | 06.cv_lite/02.cv_lite_api.py | pose.py 优化 |
| LVGL | 12.Lvgl/ | 未来 GUI 扩展 |

---

## 四、需要修复的优先级

1. 修复 voice.py — 按 PyAudio + wave 方式重写音频播放
2. 修复 wdg.py — 补全 WDT(id, timeout_ms) 参数
3. 验证 BEEP_PIN — 上板确认蜂鸣器 GPIO 引脚号
4. 优化 pose.py — 考察 cv_lite 替代几何近似的可行性

---

*来源: docs/K230/K230_PDF_Full_Summary.md, docs/K230/K230_Source_Code_Doc.md, docs/K230视觉模块/*
