# ===== 行为检测系统配置 =====

# 目标检测参数
DET_MODEL_PATH = "/flash/person_det.kmodel"      # YOLOv5n 人员检测模型路径
POSE_MODEL_PATH = "/flash/head_pose.kmodel"      # 头部姿态分类模型路径（可选）
CONF_THRESHOLD = 0.5                              # 检测置信度最低阈值
NMS_THRESHOLD = 0.45                              # 非极大值抑制的 IoU 阈值

# 摄像头参数
CAM_WIDTH = 640                                   # 图像宽度（像素）
CAM_HEIGHT = 480                                  # 图像高度（像素）
CAM_FORMAT = "RGB565"                             # 像素格式

# 行为分析参数
HEAD_DOWN_THRESHOLD = 20                          # 连续低头帧数达到此值触发报警
COOLDOWN_FRAMES = 450                             # 每人每次报警后冷却帧数（15fps 约 30 秒）

# 多目标追踪参数
IOU_THRESHOLD = 0.35                              # 追踪关联的 IoU 匹配阈值
MAX_MISSED = 15                                   # 目标连续丢失帧数超过此值则删除轨迹

# 音频报警参数
ALERT_WAV = "/flash/alert.wav"                    # 报警语音 WAV 文件路径
BEEP_PIN = 42                                     # PWM 蜂鸣器引脚号（降级方案）

# 性能优化参数
IDLE_FRAME_SKIP = 3                               # 无人员时跳过帧数（降低功耗）
POSE_GEOMETRIC = True                             # 使用几何近似替代模型推理进行头部姿态分析

# 调试参数
DEBUG = True                                      # 在图像上绘制边界框和 ID 标签
# ===== Logging System =====
LOG_ENABLED = True
LOG_RETENTION_DAYS = 30

# ===== Watchdog =====
WATCHDOG_ENABLED = True
WATCHDOG_TIMEOUT_MS = 20000
WATCHDOG_FEED_INTERVAL = 5000

# ===== Memory Monitor =====
MEMORY_WARN_THRESHOLD = 80
MEMORY_CHECK_INTERVAL = 100
