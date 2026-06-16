# Simple IOU tracker
class Tracker:
    def __init__(self, iou_threshold=0.3):
        self.tracks = {}
        self.next_id = 0
        self.iou_threshold = iou_threshold

    def _iou(self, a, b):
        ax, ay, aw, ah = a
        bx, by, bw, bh = b
        ix = max(ax, bx)
        iy = max(ay, by)
        iw = min(ax + aw, bx + bw) - ix
        ih = min(ay + ah, by + bh) - iy
        if iw <= 0 or ih <= 0:
            return 0.0
        i = iw * ih
        u = aw * ah + bw * bh - i
        return i / u if u > 0 else 0.0

    def update(self, detections):
        matched = set()
        for tid, track in self.tracks.items():
            best_iou = 0
            best_det = -1
            for i, det in enumerate(detections):
                iou = self._iou(track["bbox"], det["bbox"])
                if iou > best_iou:
                    best_iou, best_det = iou, i
            if best_iou >= self.iou_threshold:
                track["bbox"] = detections[best_det]["bbox"]
                track["score"] = detections[best_det]["score"]
                matched.add(best_det)
            else:
                track["missed"] += 1
        # prune lost tracks
        self.tracks = {tid: t for tid, t in self.tracks.items() if t["missed"] < 10}
        # add new tracks
        for i, det in enumerate(detections):
            if i not in matched:
                self.tracks[self.next_id] = {
                    "bbox": det["bbox"],
                    "score": det["score"],
                    "head_down": 0,
                    "total": 0,
                    "alerted": False,
                    "missed": 0,
                }
                self.next_id += 1
        return self.tracks
