import image

class HeadPoseAnalyzer:
    def __init__(self, model_path=None, use_geometric=True):
        self.model = None
        self.use_geometric = use_geometric
        if model_path and not use_geometric:
            import kpu
            self.model = kpu.load(model_path)

    def analyze(self, img, person_bbox):
        x, y, w, h = person_bbox
        # head ROI = upper third of person bbox
        head_roi = (x, y, w, max(4, h // 3))
        head_img = img.copy(head_roi)

        if self.model is not None:
            import kpu
            result = kpu.run(self.model, head_img)
            return result is not None  # placeholder

        return self._geo_estimate(head_img)

    def _geo_estimate(self, head_img):
        w = head_img.width()
        h = head_img.height()
        if w < 8 or h < 8:
            return False

        # Simple heuristic: compare brightness distribution in upper vs lower half
        # When looking down, lower half is darker (chin/shoulders)
        lower = head_img.copy((0, h // 2, w, h // 2))
        upper = head_img.copy((0, 0, w, h // 2))

        import image
        # Get mean grayscale values
        upper_stats = upper.get_statistics()
        lower_stats = lower.get_statistics()
        if upper_stats is None or lower_stats is None:
            return False

        upper_mean = upper_stats[0]
        lower_mean = lower_stats[0]

        # When looking down, lower region is significantly darker
        ratio = lower_mean / (upper_mean + 1)
        return ratio < 0.75

    def deinit(self):
        if self.model is not None:
            import kpu
            kpu.deinit(self.model)
            self.model = None
