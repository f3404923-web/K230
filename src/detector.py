# Person detection module
import kpu

class PersonDetector:
    def __init__(self, model_path, conf_threshold=0.5):
        self.model = kpu.load(model_path)
        self.conf_threshold = conf_threshold

    def detect(self, img):
        dets = kpu.run(self.model, img)
        persons = []
        if dets:
            for det in dets:
                x, y, w, h, score = det.rect()
                if score >= self.conf_threshold:
                    persons.append({"bbox": (x, y, w, h), "score": score})
        return persons

    def deinit(self):
        kpu.deinit(self.model)
