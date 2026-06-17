"""
Tracker 模块单元测试
测试 IoU 计算、目标关联、丢失过期、新建跟踪等核心逻辑
"""
import sys
import unittest
sys.path.insert(0, r"e:\source_code\arduino_project\K230\src")
from tracker import Tracker


def _det(x, y, w, h, score=0.8):
    """构造检测结果字典"""
    return {"bbox": (x, y, w, h), "score": score}


class TestIoU(unittest.TestCase):
    """测试 _iou 方法的各种边界情况"""

    def test_complete_overlap(self):
        """完全重叠时 IoU = 1.0"""
        trk = Tracker()
        self.assertAlmostEqual(trk._iou((0, 0, 10, 10), (0, 0, 10, 10)), 1.0)

    def test_no_overlap(self):
        """完全不重叠时 IoU = 0.0"""
        trk = Tracker()
        self.assertEqual(trk._iou((0, 0, 10, 10), (20, 20, 10, 10)), 0.0)

    def test_partial_overlap(self):
        """部分重叠时 IoU 在 0~1 之间"""
        trk = Tracker()
        iou = trk._iou((0, 0, 10, 10), (5, 0, 10, 10))
        self.assertAlmostEqual(iou, 50 / 150)

    def test_edge_touching(self):
        """边沿相接时 IoU = 0.0"""
        trk = Tracker()
        self.assertEqual(trk._iou((0, 0, 10, 10), (10, 0, 10, 10)), 0.0)

    def test_one_inside_other(self):
        """一个框完全在另一个框内部"""
        trk = Tracker()
        iou = trk._iou((0, 0, 20, 20), (5, 5, 10, 10))
        self.assertAlmostEqual(iou, 100 / 400)

    def test_zero_size_box(self):
        """宽或高为 0 的框"""
        trk = Tracker()
        self.assertEqual(trk._iou((0, 0, 0, 10), (0, 0, 10, 10)), 0.0)
        self.assertEqual(trk._iou((0, 0, 10, 0), (0, 0, 10, 10)), 0.0)

    def test_negative_coordinates(self):
        """负坐标（框的部分在画面外）"""
        trk = Tracker()
        iou = trk._iou((-5, -5, 10, 10), (0, 0, 10, 10))
        self.assertGreater(iou, 0.0)


class TestTrackerUpdate(unittest.TestCase):
    """测试 Tracker.update 的核心逻辑"""

    def test_empty_detection(self):
        """无检测结果时，missed >= max_missed 则过期移除"""
        trk = Tracker(iou_th=0.35, max_missed=2)
        trk.update([_det(0, 0, 50, 50)])
        self.assertEqual(len(trk.tracks), 1, "第一次应有 1 个跟踪")
        trk.update([])
        self.assertEqual(len(trk.tracks), 1, "丢失 1 帧，missed=1 < max_missed=2")
        trk.update([])
        self.assertEqual(len(trk.tracks), 0, "丢失 2 帧，missed=2 >= max_missed=2")

    def test_new_track_creation(self):
        """新目标创建新跟踪"""
        trk = Tracker(iou_th=0.35, max_missed=10)
        dets = [_det(0, 0, 50, 50), _det(100, 100, 40, 40)]
        trk.update(dets)
        self.assertEqual(len(trk.tracks), 2)
        for tid, t in trk.tracks.items():
            self.assertIn("bbox", t)
            self.assertIn("score", t)
            self.assertIn("head_down_count", t)
            self.assertIn("head_down", t)
            self.assertIn("alerted", t)
            self.assertIn("missed", t)

    def test_track_match(self):
        """检测到同一目标时应更新跟踪而非新建"""
        trk = Tracker(iou_th=0.35, max_missed=10)
        trk.update([_det(0, 0, 50, 50)])
        tid = list(trk.tracks.keys())[0]
        trk.update([_det(0, 0, 50, 50)])
        self.assertEqual(len(trk.tracks), 1, "应为同一个跟踪")
        self.assertIn(tid, trk.tracks, "跟踪 ID 应保持不变")

    def test_track_match_slight_movement(self):
        """目标小幅移动仍应匹配到同一跟踪"""
        trk = Tracker(iou_th=0.35, max_missed=10)
        trk.update([_det(0, 0, 50, 50)])
        tid = list(trk.tracks.keys())[0]
        trk.update([_det(5, 5, 50, 50)])
        self.assertIn(tid, trk.tracks, "小幅移动应保持同一跟踪")

    def test_mixed_scenario(self):
        """混合场景：部分匹配、部分新目标、部分丢失"""
        trk = Tracker(iou_th=0.35, max_missed=5)
        trk.update([_det(0, 0, 50, 50), _det(100, 100, 40, 40)])
        trk.update([_det(2, 2, 50, 50), _det(200, 200, 30, 30)])
        self.assertEqual(len(trk.tracks), 3)

    def test_missed_increment(self):
        """未匹配目标的 missed 计数应递增"""
        trk = Tracker(iou_th=0.35, max_missed=5)
        trk.update([_det(0, 0, 50, 50)])
        tid = list(trk.tracks.keys())[0]
        self.assertEqual(trk.tracks[tid]["missed"], 0)
        trk.update([])
        self.assertEqual(trk.tracks[tid]["missed"], 1)
        trk.update([])
        self.assertEqual(trk.tracks[tid]["missed"], 2)

    def test_track_id_increment(self):
        """next_id 应随新跟踪递增"""
        trk = Tracker()
        trk.update([_det(0, 0, 50, 50)])
        self.assertEqual(trk.next_id, 1)
        trk.update([_det(100, 100, 40, 40)])
        self.assertEqual(trk.next_id, 2)

    def test_cleanup(self):
        """cleanup 应清除所有跟踪"""
        trk = Tracker()
        trk.update([_det(0, 0, 50, 50)])
        trk.update([_det(100, 100, 40, 40)])
        self.assertEqual(len(trk.tracks), 2)
        trk.cleanup()
        self.assertEqual(len(trk.tracks), 0)
        self.assertEqual(trk.next_id, 0)

    def test_return_type(self):
        """update 应返回 tracks 字典"""
        trk = Tracker()
        result = trk.update([_det(0, 0, 50, 50)])
        self.assertIs(result, trk.tracks)


if __name__ == "__main__":
    unittest.main()
