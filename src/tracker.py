import gc

class Tracker:
    def __init__(self, iou_th=0.35, max_missed=15):
        self.tracks = {}
        self.next_id = 0
        self.iou_th = iou_th
        self.max_missed = max_missed

    def _iou(self, a, b):
        ax, ay, aw, ah = a
        bx, by, bw, bh = b
        ix = max(ax, bx)
        iy = max(ay, by)
        iw = min(ax + aw, bx + bw) - ix
        ih = min(ay + ah, by + bh) - iy
        if iw <= 0 or ih <= 0:
            return 0.0
        inter = iw * ih
        union = aw * ah + bw * bh - inter
        return inter / union if union > 0 else 0.0

    def update(self, detections):
        matched_dets = set()
        # associate existing tracks to detections
        for tid, track in self.tracks.items():
            best_iou = self.iou_th
            best_idx = -1
            for i, det in enumerate(detections):
                iou = self._iou(track["bbox"], det["bbox"])
                if iou > best_iou:
                    best_iou, best_idx = iou, i
            if best_idx >= 0:
                track["bbox"] = detections[best_idx]["bbox"]
                track["score"] = detections[best_idx]["score"]
                track["missed"] = 0
                matched_dets.add(best_idx)
            else:
                track["missed"] += 1

        # remove stale tracks
        self.tracks = {
            tid: t for tid, t in self.tracks.items()
            if t["missed"] < self.max_missed
        }

        # spawn new tracks for unmatched detections
        for i, det in enumerate(detections):
            if i not in matched_dets:
                self.tracks[self.next_id] = {
                    "bbox": det["bbox"],
                    "score": det["score"],
                    "head_down_count": 0,
                    "head_down": False,
                    "alerted": False,
                    "missed": 0,
                }
                self.next_id += 1

        return self.tracks

    def cleanup(self):
        self.tracks.clear()
        self.next_id = 0
        gc.collect()
