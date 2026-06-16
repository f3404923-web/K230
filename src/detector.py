import kpu
import gc

class PersonDetector:
    def __init__(self, model_path, conf_th=0.5, nms_th=0.45):
        self.model = kpu.load(model_path)
        self.conf_th = conf_th
        self.nms_th = nms_th

    def detect(self, img):
        if self.model is None:
            return []
        dets = kpu.run(self.model, img)
        persons = []
        if not dets:
            return persons

        # Parse YOLO output
        for obj in dets:
            x, y, w, h, score = obj.rect()
            if score >= self.conf_th:
                persons.append({
                    "bbox": (x, y, w, h),
                    "score": score,
                })
        # NMS
        kept = self._nms(persons, self.nms_th)
        return kept

    def _nms(self, dets, threshold):
        if not dets:
            return []
        dets.sort(key=lambda d: d["score"], reverse=True)
        keep = []
        while dets:
            best = dets.pop(0)
            keep.append(best)
            dets = [d for d in dets if self._iou(best["bbox"], d["bbox"]) < threshold]
        return keep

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

    def deinit(self):
        if self.model is not None:
            kpu.deinit(self.model)
            self.model = None
        gc.collect()
