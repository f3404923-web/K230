class BehaviorStateMachine:
    IDLE = 0
    TRACKING = 1
    ALERT = 2

    def __init__(self):
        self.state = self.IDLE
        self._frame_count = 0

    def update(self, tracks, head_down_threshold, cooldown_frames):
        self._frame_count += 1

        if not tracks:
            self.state = self.IDLE
            return []

        alerts = []
        for tid, t in tracks.items():
            if t.get("alerted", False):
                continue
            if t.get("head_down", False):
                t["head_down_count"] = t.get("head_down_count", 0) + 1
            else:
                t["head_down_count"] = max(0, t.get("head_down_count", 0) - 2)

            if t["head_down_count"] >= head_down_threshold:
                alerts.append(tid)
                t["alerted"] = True
                t["head_down_count"] = 0
                self.state = self.ALERT

        if alerts:
            self.state = self.ALERT
        elif tracks:
            self.state = self.TRACKING

        # Cooldown: reset alerted flag after N frames
        for tid, t in tracks.items():
            if t.get("alerted", False) and t.get("_cooldown", 0) > cooldown_frames:
                t["alerted"] = False
                t["_cooldown"] = 0
            elif t.get("alerted", False):
                t["_cooldown"] = t.get("_cooldown", 0) + 1

        return alerts
