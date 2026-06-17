# K230 硬件参考手册

> 来源：Yahboom Technology (https://www.yahboom.com/study/k230)
> 文档版本：v1.0 | 2026-06-16

## 1. 芯片规格

| 项目 | 参数 |
|------|------|
| CPU | 双核 RISC-V 处理器 |
| 大核 | 1.8GHz |
| AI 算力 | 6TOPS 等效算力 |
| NPU | 新一代 KPU 智能计算单元 |
| 内存 | 1GB 运行内存 |
| 存储 | TF 卡扩展 |
| 特点 | 低延迟、高性能、低功耗、快速启动 |

## 2. 供电规范

| 项目 | 参数 |
|------|------|
| 供电方式 | Type-C / 通讯接口 |
| 电压 | 5V |
| 电流 | 0.5-0.8A |
| 建议 | 使用 USB 3.0 接口 |

## 3. 接口与GPIO

- FPIOA（IOMUX），每个GPIO绑定特定功能之一
- 通过Call FPIOA.help()查看具体映射
- 支持多主控通讯：ESP32/Jetson/STM32/Arduino等

## 4. 固件与软件

- Canmv IDE：官方 MicroPython 开发环境
- 出厂固件预烧录在 TF 卡中
- 开机自启程序：/sd/main.py
- 下载内容：固件源码、IDE、烧录工具、3D模型

## 5. 常见问题

1. 供电电流大，建议 USB 3.0 接口
2. 摄像头焦距固定不可调
3. FPIOA 只能绑定特定功能之一
4. 散热片请勿拔撬以免损坏芯片
5. 黑屏恢复：检查 TF 卡 main.py 或重新烧录固件

## 6. 例程

- AI 视觉：人脸检测、Apriltag、OCR、车牌识别
- 多主控通讯：ESP32/Jetson/STM32/Arduino等
- 拓展：轮式底盘、云台、电赛赛题

## 7. 调试注意事项

- 日志路径：/sd/logs/YYYY-MM-DD.log
- 崩溃堆栈：/sd/logs/crash_YYYY-MM-DD.log
- 看门狗超时：20秒
- 开机计数：/sd/boot_count.txt
- 复位后初始化时间：3-5秒
- 串口波特率：921600

---
*基于 Yahboom 官方页面整理*
