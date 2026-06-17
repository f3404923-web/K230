"""
BehaviorStateMachine 模块单元测试
测试状态切换、head_down 计数、冷却逻辑等核心行为
"""
import sys
import unittest
sys.path.insert(0, r"e:\source_code\arduino_project\K230\src")
from behavior import BehaviorStateMachine


def _track(head_down, alerted=False, head_down_count=0, cooldown=0):
    """构造跟踪数据字典"""
    return {
        "head_down": head_down,
        "alerted": alerted,
        "head_down_count": head_down_count,
        "_cooldown": cooldown,
    }


class TestInitialState(unittest.TestCase):
    """测试状态机初始状态"""

    def test_initial_state_idle(self):
        """初始状态应为 IDLE"""
        bsm = BehaviorStateMachine()
        self.assertEqual(bsm.state, bsm.IDLE)

    def test_frame_count_starts_zero(self):
        """帧计数器初始为 0"""
        bsm = BehaviorStateMachine()
        self.assertEqual(bsm._frame_count, 0)


class TestStateTransitions(unittest.TestCase):
    """测试 IDLE / TRACKING / ALERT 状态切换"""

    def test_no_tracks_stays_idle(self):
        """无跟踪目标时保持 IDLE"""
        bsm = BehaviorStateMachine()
        result = bsm.update({}, head_down_threshold=5, cooldown_frames=450)
        self.assertEqual(bsm.state, bsm.IDLE)
        self.assertEqual(result, [])

    def test_tracks_without_head_down_goes_tracking(self):
        """有目标但无人低头 → TRACKING"""
        bsm = BehaviorStateMachine()
        tracks = {0: _track(head_down=False)}
        result = bsm.update(tracks, head_down_threshold=5, cooldown_frames=450)
        self.assertEqual(bsm.state, bsm.TRACKING)
        self.assertEqual(result, [])

    def test_accumulating_head_down_triggers_alert(self):
        """head_down 累计达阈值 → ALERT"""
        bsm = BehaviorStateMachine()
        tracks = {0: _track(head_down=True, head_down_count=0)}
        for i in range(5):
            tracks[0]["head_down"] = True
            result = bsm.update(tracks, head_down_threshold=5, cooldown_frames=450)
        self.assertEqual(bsm.state, bsm.ALERT)
        self.assertEqual(result, [0], "应返回触发报警的目标 ID")

    def test_head_down_resets_after_alert(self):
        """报警后 head_down_count 应重置为 0"""
        bsm = BehaviorStateMachine()
        tracks = {0: _track(head_down=True, head_down_count=0)}
        for i in range(5):
            tracks[0]["head_down"] = True
            bsm.update(tracks, head_down_threshold=5, cooldown_frames=450)
        self.assertEqual(tracks[0]["head_down_count"], 0)

    def test_alerted_flag_set(self):
        """报警后目标应标记 alerted=True"""
        bsm = BehaviorStateMachine()
        tracks = {0: _track(head_down=True, head_down_count=0)}
        for i in range(5):
            tracks[0]["head_down"] = True
            bsm.update(tracks, head_down_threshold=5, cooldown_frames=450)
        self.assertTrue(tracks[0]["alerted"])

    def test_alerted_target_skipped(self):
        """已报警目标不应再次触发"""
        bsm = BehaviorStateMachine()
        tracks = {0: _track(head_down=True, alerted=True, head_down_count=4)}
        result = bsm.update(tracks, head_down_threshold=5, cooldown_frames=450)
        self.assertEqual(result, [], "已报警目标应被跳过")

    def test_tracks_to_empty_returns_to_idle(self):
        """有目标后全部消失 → 回到 IDLE"""
        bsm = BehaviorStateMachine()
        tracks = {0: _track(head_down=False)}
        bsm.update(tracks, head_down_threshold=5, cooldown_frames=450)
        self.assertEqual(bsm.state, bsm.TRACKING)
        bsm.update({}, head_down_threshold=5, cooldown_frames=450)
        self.assertEqual(bsm.state, bsm.IDLE)


class TestHeadDownCount(unittest.TestCase):
    """测试 head_down 计数值的增减逻辑"""

    def test_head_down_increment(self):
        """head_down=True 时计数 +1"""
        bsm = BehaviorStateMachine()
        tracks = {0: _track(head_down=True, head_down_count=0)}
        bsm.update(tracks, head_down_threshold=10, cooldown_frames=450)
        self.assertEqual(tracks[0]["head_down_count"], 1)
        bsm.update(tracks, head_down_threshold=10, cooldown_frames=450)
        self.assertEqual(tracks[0]["head_down_count"], 2)

    def test_head_up_decrement(self):
        """head_down=False 时计数 -2（不低于 0）"""
        bsm = BehaviorStateMachine()
        tracks = {0: _track(head_down=True, head_down_count=5)}
        tracks[0]["head_down"] = False
        bsm.update(tracks, head_down_threshold=10, cooldown_frames=450)
        self.assertEqual(tracks[0]["head_down_count"], 3)

    def test_head_up_stops_at_zero(self):
        """head_down_count 不应低于 0"""
        bsm = BehaviorStateMachine()
        tracks = {0: _track(head_down=False, head_down_count=1)}
        bsm.update(tracks, head_down_threshold=10, cooldown_frames=450)
        self.assertEqual(tracks[0]["head_down_count"], 0)
        bsm.update(tracks, head_down_threshold=10, cooldown_frames=450)
        self.assertEqual(tracks[0]["head_down_count"], 0)


class TestCooldown(unittest.TestCase):
    """测试报警后的冷却逻辑"""

    def test_cooldown_increments(self):
        """报警后每帧冷却计数 +1"""
        bsm = BehaviorStateMachine()
        tracks = {0: _track(head_down=True, head_down_count=0)}
        for i in range(5):
            tracks[0]["head_down"] = True
            bsm.update(tracks, head_down_threshold=5, cooldown_frames=450)
        # 报警触发同一帧 _cooldown 变成 1，再更新一帧后变成 2
        tracks[0]["head_down"] = True
        bsm.update(tracks, head_down_threshold=5, cooldown_frames=450)
        self.assertEqual(tracks[0]["_cooldown"], 2)

    def test_cooldown_prevents_re_alert(self):
        """冷却期间不应再次报警"""
        bsm = BehaviorStateMachine()
        tracks = {0: _track(head_down=True, head_down_count=0)}
        for i in range(5):
            tracks[0]["head_down"] = True
            bsm.update(tracks, head_down_threshold=5, cooldown_frames=450)
        for i in range(450):
            tracks[0]["head_down"] = True
            result = bsm.update(tracks, head_down_threshold=5, cooldown_frames=450)
            self.assertEqual(result, [], f"冷却第 {i+1} 帧不应报警")

    def test_cooldown_expiry_allows_re_alert(self):
        """冷却结束后应允许再次报警"""
        bsm = BehaviorStateMachine()
        tracks = {0: _track(head_down=True, head_down_count=0)}
        # 触发第一次报警（5 帧累积）
        for i in range(5):
            tracks[0]["head_down"] = True
            bsm.update(tracks, head_down_threshold=5, cooldown_frames=2)
        self.assertTrue(tracks[0]["alerted"])
        # 当前 _cooldown=1（报警触发同一帧设置）
        # 需要 _cooldown > 2 才能解除冷却
        # 第 1 帧: _cooldown=1, 1>2=F, _cooldown=2
        # 第 2 帧: _cooldown=2, 2>2=F, _cooldown=3
        # 第 3 帧: _cooldown=3, 3>2=T, alerted=False
        tracks[0]["head_down"] = True
        bsm.update(tracks, head_down_threshold=5, cooldown_frames=2)
        bsm.update(tracks, head_down_threshold=5, cooldown_frames=2)
        bsm.update(tracks, head_down_threshold=5, cooldown_frames=2)
        self.assertFalse(tracks[0]["alerted"], "冷却解除")
        # 重新累计 5 帧，应再次报警
        for i in range(5):
            tracks[0]["head_down"] = True
            result = bsm.update(tracks, head_down_threshold=5, cooldown_frames=2)
        self.assertEqual(result, [0], "冷却解除后应能再次报警")


class TestMultipleTargets(unittest.TestCase):
    """测试多目标场景"""

    def test_one_trigger_one_normal(self):
        """一个目标触发报警，另一个正常跟踪"""
        bsm = BehaviorStateMachine()
        tracks = {
            0: _track(head_down=True, head_down_count=4),
            1: _track(head_down=False, head_down_count=0),
        }
        result = bsm.update(tracks, head_down_threshold=5, cooldown_frames=450)
        self.assertIn(0, result, "目标 0 应触发报警")
        self.assertNotIn(1, result, "目标 1 不应触发报警")

    def test_frame_count_increment(self):
        """帧计数器应递增"""
        bsm = BehaviorStateMachine()
        bsm.update({0: _track(head_down=True)}, head_down_threshold=5, cooldown_frames=450)
        bsm.update({0: _track(head_down=False)}, head_down_threshold=5, cooldown_frames=450)
        self.assertEqual(bsm._frame_count, 2)


if __name__ == "__main__":
    unittest.main()
