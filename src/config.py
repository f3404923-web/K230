# Behaviour Detection Configuration
HEAD_DOWN_THRESHOLD = 20       # frames before alert
COOLDOWN_FRAMES = 450          # 30s @15fps cooldown per person
CONF_THRESHOLD = 0.5           # detection confidence
FRAME_WIDTH = 640
FRAME_HEIGHT = 480
POSE_MODEL_PATH = "/sd/head_pose.kmodel"
DET_MODEL_PATH = "/sd/person_det.kmodel"
ALERT_WAV_PATH = "/sd/alert.wav"
USE_GEOMETRIC_POSE = True      # True = no pose model needed
IOU_THRESHOLD = 0.3            # tracker IOU match
