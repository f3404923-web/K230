# Behaviour Detection System - Main Entry
import time
from config import Config
from camera import Camera
from detector import PersonDetector
from tracker import Tracker
from behavior import BehaviorStateMachine
from voice import VoiceAlert

def main():
    cam = Camera(640, 480)
    detector = PersonDetector(Config.DET_MODEL_PATH, Config.CONF_THRESHOLD)
    tracker = Tracker(Config.IOU_THRESHOLD)
    fsm = BehaviorStateMachine(Config)
    voice = VoiceAlert()

    frame_count = 0
    while True:
        frame_count += 1
        img = cam.capture()

        # Skip frames when idle
        if fsm.state == fsm.IDLE and frame_count % 3 != 0:
            continue

        persons = detector.detect(img)
        tracks = tracker.update(persons)
        alerts = fsm.update(tracks)

        for tid in alerts:
            voice.beep()
            print(f"ALERT: Person {tid} looking down repeated")

        if Config.DEBUG and tracks:
            for tid, t in tracks.items():
                x, y, w, h = t["bbox"]
                img.draw_rectangle(x, y, w, h)
                img.draw_string(x, y - 10, str(tid))

        time.sleep_ms(10)

    cam.deinit()
    detector.deinit()

if __name__ == "__main__":
    main()
