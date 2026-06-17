from media.pipe import Pipe


class HeadPoseAnalyzer:
    """头部姿态分析模块，判断行人是否低头看手�?""

    def __init__(self, model_path=None, use_geometric=True):
        """
        初始化头部姿态分析器

        Args:
            model_path: KMODEL 模型路径（可选，几何近似时传 None�?            use_geometric: 使用几何近似方法替代模型推理
        """
        self.model = None
        self.use_geometric = use_geometric
        # 如果提供了模型路径且不使用几何近似，则加�?KMODEL
        if model_path and not use_geometric:
            self.model = Pipe(model_path)
            self.model.load()

    def analyze(self, img, person_bbox):
        """
        分析指定人员的头部姿态，判断是否低头

        Args:
            img: 原始图像�?            person_bbox: 人员边界�?(x, y, w, h)

        Returns:
            是否在看手机（低头）
        """
        x, y, w, h = person_bbox
        # 头部 ROI = 人员边界框的上三分之一区域
        head_roi = (x, y, w, max(4, h // 3))
        head_img = img.copy(head_roi)

        # 使用 KMODEL 进行头部姿态分�?        if self.model is not None:
            result = self.model.forward(head_img)
            return result is not None  # 占位逻辑，需根据实际模型输出调整

        # 使用几何近似方法判断
        return self._geo_estimate(head_img)

    def _geo_estimate(self, head_img):
        """
        几何近似法：通过头部 ROI 上半部和下半部的亮度分布判断是否低头
        低头时下巴和肩部区域更暗，导致下半部平均亮度低于上半�?
        Args:
            head_img: 头部 ROI 图像

        Returns:
            是否低头
        """
        w = head_img.width()
        h = head_img.height()
        if w < 8 or h < 8:
            return False

        # 将头�?ROI 分为上下两半
        lower = head_img.copy((0, h // 2, w, h // 2))
        upper = head_img.copy((0, 0, w, h // 2))

        # 获取上下半部的平均灰度�?        upper_stats = upper.get_statistics()
        lower_stats = lower.get_statistics()
        if upper_stats is None or lower_stats is None:
            return False

        upper_mean = upper_stats.l_mean() if hasattr(upper_stats, "l_mean") else upper_stats[0]
        lower_mean = lower_stats.l_mean() if hasattr(lower_stats, "l_mean") else lower_stats[0]

        # 低头时下半部明显更暗，判断亮度比是否低于阈�?        ratio = lower_mean / (upper_mean + 1)
        result = ratio < 0.75

        # ��ʽ�ͷ��м�ͼ�񸱱�����ֹ�ڴ�й©
        del upper, lower
        del upper_stats, lower_stats
        del head_img

        return result

    def deinit(self):
        """释放模型资源"""
        if self.model is not None:
            self.model.deinit()
            self.model = None
