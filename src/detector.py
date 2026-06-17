from media.pipe import Pipe
import gc


class PersonDetector:
    """人员检测模块，使用 K230 的 Pipe API 加载 KMODEL 进行 YOLO 推理"""

    def __init__(self, model_path, conf_th=0.5, nms_th=0.45):
        """
        初始化检测器，加载 YOLOv5n KMODEL 模型

        Args:
            model_path: 模型文件路径（如 /sd/person_det.kmodel）
            conf_th: 检测置信度阈值
            nms_th: 非极大值抑制的 IoU 阈值
        """
        # 使用 media.pipe.Pipe 加载 KMODEL（K230 标准 API，替代旧版 kpu）
        self.model = Pipe(model_path)
        self.model.load()
        self.conf_th = conf_th
        self.nms_th = nms_th

    def detect(self, img):
        """
        对输入图像进行目标检测，返回人员边界框列表

        Args:
            img: 输入图像帧

        Returns:
            包含边界框和置信度的字典列表
        """
        if self.model is None:
            return []

        # 执行 KMODEL 前向推理
        dets = self._safe_forward(img)
        persons = []
        if not dets:
            return persons

        # 解析 YOLO 输出结果，提取边界框和置信度
        for obj in dets:
            x, y, w, h, score = obj.rect()
            if score >= self.conf_th:
                persons.append({
                    "bbox": (x, y, w, h),
                    "score": score,
                })

        # 执行非极大值抑制，去除重叠检测框
        kept = self._nms(persons, self.nms_th)
        return kept

    def _safe_forward(self, img):
        try:
            r = self.model.forward(img)
            return r if r is not None else []
        except Exception:
            return []

    def _nms(self, dets, threshold):
        """
        非极大值抑制（NMS），按置信度排序后去除重叠框

        Args:
            dets: 检测结果列表
            threshold: IoU 阈值，高于此值的重叠框被抑制

        Returns:
            抑制后的检测结果列表
        """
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
        """
        计算两个边界框的交并比（IoU）

        Args:
            a, b: 边界框元组 (x, y, w, h)

        Returns:
            IoU 值（0.0 ~ 1.0）
        """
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
        """释放模型资源，回收内存"""
        if self.model is not None:
            self.model.deinit()
            self.model = None
        gc.collect()
