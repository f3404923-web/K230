import gc


class Tracker:
    """多目标追踪器，基于 IoU 将当前检测帧与已有轨迹关联"""

    def __init__(self, iou_th=0.35, max_missed=15):
        """
        初始化追踪器

        Args:
            iou_th: IoU 匹配阈值，高于此值视为同一目标
            max_missed: 最大丢失帧数，超过此值删除轨迹
        """
        self.tracks = {}        # 当前活跃轨迹字典 {id: track_data}
        self.next_id = 0        # 下一个新轨迹的 ID
        self.iou_th = iou_th
        self.max_missed = max_missed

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

    def update(self, detections):
        """
        用当前帧检测结果更新轨迹

        Args:
            detections: 当前帧检测结果列表

        Returns:
            更新后的轨迹字典
        """
        matched_dets = set()
        # 将已有轨迹与当前检测结果关联
        for tid, track in self.tracks.items():
            best_iou = self.iou_th
            best_idx = -1
            for i, det in enumerate(detections):
                iou = self._iou(track["bbox"], det["bbox"])
                if iou > best_iou:
                    best_iou, best_idx = iou, i
            if best_idx >= 0:
                # 匹配成功：更新轨迹位置
                track["bbox"] = detections[best_idx]["bbox"]
                track["score"] = detections[best_idx]["score"]
                track["missed"] = 0
                matched_dets.add(best_idx)
            else:
                # 未匹配：丢失帧计数 +1
                track["missed"] += 1

        # 删除超过最大丢失帧数的过期轨迹
        self.tracks = {
            tid: t for tid, t in self.tracks.items()
            if t["missed"] < self.max_missed
        }

        # 为未匹配的检测结果创建新轨迹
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
        """清空所有轨迹数据，回收内存"""
        self.tracks.clear()
        self.next_id = 0
        gc.collect()
