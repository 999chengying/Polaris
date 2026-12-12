# -*- coding: utf-8 -*-
# Copyright (c) 2026 999chengying / Polaris Project
# Licensed under the Apache License, Version 2.0

"""
Polaris 第三环：错卦奇点防御总线 v1.1

v1.1 变更（相对 v1.0）：
1. break_deadlock 从 +5 改为 ×3+5，统一为"奇偶翻转"算子：
   - 对偶数 2→1/4→7/6→3/8→9 翻奇；
   - 对奇数 1→8/3→4/7→6/9→2 翻偶；
   - 对 5→10（中宫归零，按 06 附录 "0 记为 10"）。
2. 吸收 demo_singularity_bus 的 run_guardrail（遍历 stream 检测死锁并破局）。
   删除 demo_singularity_bus 的"三分支"（全5→+6、全1或全9→×3、其他→×9），
   因为 +6 不改奇偶（M82 已裁决），三分支不一致。
"""

class SingularityRing:
    """错卦奇点防御：死锁检测 + ×3+5 破局。"""

    def __init__(self, history_size: int = 6):
        self.history = []
        self.history_size = history_size

    def is_deadlock(self, state) -> bool:
        """连续 3 次相同，或 A→B→A→B 震荡。"""
        self.history.append(state)
        if len(self.history) > self.history_size:
            self.history.pop(0)
        if len(self.history) >= 3 and len(set(self.history[-3:])) == 1:
            return True
        if len(self.history) >= 4 \
                and self.history[-1] == self.history[-3] \
                and self.history[-2] == self.history[-4]:
            return True
        return False

    def break_deadlock(self, state):
        """v1.1：统一 ×3+5。对偶数翻奇、对奇数翻偶、对 5 归零(10)。"""
        return tuple(((x * 3 + 5) % 10) or 10 for x in state)

    def run_guardrail(self, stream, verbose: bool = True):
        """遍历 stream，检测死锁 → 调用 break_deadlock → 清空 history。
        返回 [(step, old_state, new_state), ...]。
        """
        log = []
        for step, state in enumerate(stream):
            if self.is_deadlock(state):
                old = state
                new = self.break_deadlock(state)
                self.history.clear()
                self.history.append(new)
                log.append((step, old, new))
                if verbose:
                    print(f"步{step}: {old} → {new}")
        return log


if __name__ == "__main__":
    print("=" * 60)
    print("Polaris 第三环 v1.1 自测")
    print("=" * 60)

    print("\n[1] break_deadlock 对全部值的奇偶翻转：")
    for x in range(1, 11):
        y = ((x * 3 + 5) % 10) or 10
        print(f"  {x:>2} → {y:>2}  ({'偶' if y % 2 == 0 else '奇'})")

    print("\n[2] run_guardrail 死锁流：")
    ring = SingularityRing()
    stream = [
        (3, 4, 2),
        (8, 7, 6),
        (5, 5, 5), (5, 5, 5), (5, 5, 5),
        (9, 9, 9), (1, 1, 1), (9, 9, 9), (1, 1, 1),
    ]
    ring.run_guardrail(stream)

    print("\n[3] 与旧版 +5 对比：")
    print(f"  (5,5,5): 旧(+5)→{tuple((x+5)%10 or 10 for x in (5,5,5))}  "
          f"新(×3+5)→{tuple(((x*3+5)%10) or 10 for x in (5,5,5))}")
    print(f"  (2,4,6): 旧(+5)→{tuple((x+5)%10 or 10 for x in (2,4,6))}  "
          f"新(×3+5)→{tuple(((x*3+5)%10) or 10 for x in (2,4,6))}")
