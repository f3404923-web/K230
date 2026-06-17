class BehaviorStateMachine:
    """行为状态机，管理 IDLE / TRACKING / ALERT 三种状态转换"""

    IDLE = 0        # 空闲：画面中无人
    TRACKING = 1    # 追踪：有人在画面中但未触发报警
    ALERT = 2       # 报警：检测到低头行为达到阈值

    def __init__(self):
        """初始化状态机，初始状态为 IDLE"""
        self.state = self.IDLE
        self._frame_count = 0

    def update(self, tracks, head_down_threshold, cooldown_frames):
        """
        更新状态机，根据追踪结果判断是否切换状态

        Args:
            tracks: 当前轨迹字典
            head_down_threshold: 触发报警所需的连续低头帧数
            cooldown_frames: 单次报警后的冷却帧数

        Returns:
            触发报警的目标 ID 列表
        """
        self._frame_count += 1

        # 无人时回到空闲状态
        if not tracks:
            self.state = self.IDLE
            return []

        alerts = []
        # 遍历每个追踪目标，累积低头计数
        for tid, t in tracks.items():
            if t.get("alerted", False):
                continue
            # 低头帧数累加，非低头帧数递减
            if t.get("head_down", False):
                t["head_down_count"] = t.get("head_down_count", 0) + 1
            else:
                t["head_down_count"] = max(0, t.get("head_down_count", 0) - 2)

            # 低头帧数达到阈值，触发报警
            if t["head_down_count"] >= head_down_threshold:
                alerts.append(tid)
                t["alerted"] = True
                t["head_down_count"] = 0
                self.state = self.ALERT

        # 更新状态：报警或追踪中
        if alerts:
            self.state = self.ALERT
        elif tracks:
            self.state = self.TRACKING

        # 冷却逻辑：报警后经过指定帧数才允许再次报警
        for tid, t in tracks.items():
            if t.get("alerted", False) and t.get("_cooldown", 0) > cooldown_frames:
                t["alerted"] = False
                t["_cooldown"] = 0
            elif t.get("alerted", False):
                t["_cooldown"] = t.get("_cooldown", 0) + 1

        return alerts
