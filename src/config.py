# ===== Behaviour Detection Configuration =====

# Detection
DET_MODEL_PATH = "/sd/person_det.kmodel"      # YOLOv5n person detector
POSE_MODEL_PATH = "/sd/head_pose.kmodel"      # head pose classifier (optional)
CONF_THRESHOLD = 0.5                          # min detection confidence
NMS_THRESHOLD = 0.45                          # non-max suppression

# Camera
CAM_WIDTH = 640
CAM_HEIGHT = 480
CAM_FORMAT = "RGB565"

# Behaviour
HEAD_DOWN_THRESHOLD = 20    # consecutive frames to trigger alert
COOLDOWN_FRAMES = 450       # 30s @ 15fps cooldown per person

# Tracking
IOU_THRESHOLD = 0.35        # IOU match threshold
MAX_MISSED = 15             # remove track after N frames missing

# Audio
ALERT_WAV = "/sd/alert.wav"
BEEP_PIN = 22               # fallback PWM buzzer pin

# Performance
IDLE_FRAME_SKIP = 3         # skip frames when no person
POSE_GEOMETRIC = True       # use geometric approx instead of model

# Debug
DEBUG = True                # draw bboxes and IDs on frame
