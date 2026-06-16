# Head pose analysis
class HeadPoseAnalyzer:
    def __init__(self, model_path=None):
        self.model_path = model_path
        self.model = None
        if model_path:
            import kpu
            self.model = kpu.load(model_path)

    def analyze(self, img, person_bbox):
        x, y, w, h = person_bbox
        head_roi = (x, y, w, max(1, h // 3))
        head_img = img.copy(head_roi)
        if self.model:
            import kpu
            result = kpu.run(self.model, head_img)
            return self._parse_result(result)
        return self._geo_estimate(head_img)

    def _geo_estimate(self, head_img):
        w, h = head_img.width(), head_img.height()
        if w < 4 or h < 4:
            return False
        top_half = head_img.copy((0, 0, w, h // 2))
        bottom_half = head_img.copy((0, h // 2, w, h // 2))
        import image
        top_score = image.draw_image(None)  # placeholder
        return False  # geometric fallback

    def _parse_result(self, result):
        return result is not None
