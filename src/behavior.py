# Behavior state machine
class BehaviorStateMachine:
    IDLE = 0
    TRACKING = 1
    ALERT = 2

    def __init__(self, config):
        self.state = self.IDLE
        self.config = config

    def update(self, tracks):
        if not tracks:
            self.state = self.IDLE
            return None
        alerts = []
        for tid, track in tracks.items():
            if track["alerted"]:
                continue
            track["total"] += 1
            if track.get("head_down", False):
                track["head_down"] += 1
            else:
                track["head_down"] = max(0, track["head_down"] - 1)
            if track["head_down"] >= self.config.HEAD_DOWN_THRESHOLD:
                alerts.append(tid)
                track["alerted"] = True
                track["head_down"] = 0
                self.state = self.ALERT
        if not alerts and tracks:
            self.state = self.TRACKING
        return alerts
