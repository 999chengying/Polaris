# -*- coding: utf-8 -*-
# Copyright (c) 2026 999chengying / Polaris Project
# Licensed under the Apache License, Version 2.0

"""
Polaris 第二环变体：纯外围 8 元环（不含面心 5）

⚠️ 本文件是变体示例，不是权威版。
   权威版见 src/polaris/bus/ring2_cruise.py（9 元环，含面心 5 归中节点）。
   本变体展示"不含 5 的 8 元环"作为另一种可能，仅供研究参考。

与 ring2_cruise 的区别：
- ring2_cruise：ENDLESS_CYCLE = [2,3,1,4,9,7,8,6,5]，含面心 5。
- 本变体：RING_PATH = [1,9,7,6,8,2,4,3]，不含 5。

TERMINOLOGY.md 第五节已裁决：含 5 版为权威（3:1 多数 + 06 文档写"...8→6→(面心5)→2"）。
"""

RING_PATH = [1, 9, 7, 6, 8, 2, 4, 3]


class HoutianScanBusVariant:
    """纯外围 8 元环巡航（变体）。"""

    def __init__(self):
        self.ring_path = RING_PATH

    def cruise_scan(self, start_node, steps=8):
        if start_node not in self.ring_path:
            print(f"错误：起点 {start_node} 不在外围环中。")
            return
        idx = self.ring_path.index(start_node)
        visited = []
        for i in range(steps):
            cur = self.ring_path[idx]
            visited.append(cur)
            idx = (idx + 1) % len(self.ring_path)
        print(f"[变体·8元环] 起点 {start_node} 巡航 {steps} 步：")
        print(f"  {' → '.join(map(str, visited))}")
        print(f"  权威版请见 src/polaris/bus/ring2_cruise.py（9 元含 5）")


if __name__ == "__main__":
    bus = HoutianScanBusVariant()
    bus.cruise_scan(start_node=8, steps=8)
