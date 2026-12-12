# -*- coding: utf-8 -*-
# Copyright (c) 2026 999chengying / Polaris Project
# Licensed under the Apache License, Version 2.0

"""
Polaris PTPP (Topological Projection Protocol) Gateway v1.1

v1.1 修复（相对 v1.0）：
1. 投影从 `abs_mean` 改为 `方差 + 符号`，符合 docs/04 "切片计算方差与符号"。
   v1.0 的 `abs_mean` 丢弃符号，导致 "乱跳小值" 与 "全正大值" 无法区分。
2. PASS 阈值从硬编码 `>= 7` 改为可配置参数，并附标定说明。
   v1.0 的 `>= 7` 在均匀分布下是 30% 通过率，但未在真实 hidden_states 上标定。
3. 保留 `consensus = (d1*3 + d2*5 + d3*7) % 10` 公式不变，保证与 v1.0 可比。

【标定说明 —— 必读】
本模块的 `pass_threshold` 默认值 7 继承自 v1.0，**未经真实 hidden_states 标定**。
标定方法：
  1. 用 run_real_model_benchmark.py 同时喂 right_answer 与 hallucinated_answer；
  2. 收集两组样本的 consensus 分布；
  3. 取使 TPR 与 (1-FPR) 之和最大的阈值；
  4. 把标定结果写入 `PTPPConfig.pass_threshold`，并在 CHANGELOG 记录标定日期与样本量。
在标定完成前，任何 "FPR=0%" 或 "TPR=100%" 的主张都应标注为 "未标定"。
"""

from typing import List, Tuple, Dict
from dataclasses import dataclass


@dataclass
class PTPPConfig:
    """PTPP 可配置参数。默认值继承 v1.0，标注为 '未标定'。"""
    pass_threshold: int = 7          # consensus >= 此值判 PASS；未标定
    variance_scale: int = 20         # 方差桶缩放：v_bucket = min(4, int(var * scale))
    variance_bucket_max: int = 4     # 方差桶上限，决定 (v_bucket*2+sign) 的数值范围
    fallback_center: Tuple[int,int,int] = (3, 3, 3)


class MetaObserver:
    """元观测者：检测高频震荡与连续同质化（防复读机）。"""

    def __init__(self, threshold: int = 3):
        self.threshold = threshold
        self.history: List[int] = []

    def observe(self, current_val: int) -> Tuple[int, str]:
        self.history.append(current_val)
        if len(self.history) > 10:
            self.history.pop(0)

        if len(self.history) >= 4:
            if self.history[-1] == self.history[-3] and self.history[-2] == self.history[-4]:
                return current_val, "⚠️ 死锁警报：检测到高频震荡（复读机前兆）！建议强制破局。"

        if len(self.history) >= self.threshold:
            if len(set(self.history[-self.threshold:])) == 1:
                return current_val, f"⚠️ 死锁警报：连续 {self.threshold} 步状态同质化！触发中宫强制重置。"

        return current_val, "正常演化"


def hash_project_float_to_small_model(
    features: List[float],
    config: PTPPConfig = None,
) -> Tuple[int, int, int]:
    """
    拓扑投影：高维浮点特征 → 3D 纯整数坐标 (d1, d2, d3)，d_i ∈ 1..10。

    v1.1 算法（方差 + 符号）：
      seg = 特征切片；mean = 均值；var = 方差；sign = 0 if mean>=0 else 1
      v_bucket = min(variance_bucket_max, int(var * variance_scale))
      d_i = (v_bucket * 2 + sign) % 10 or 10
    这样 d_i 同时携带 "能量强度（方差）" 与 "方向（符号）"，弥补 v1.0 的符号丢失。
    """
    if config is None:
        config = PTPPConfig()

    n = len(features)
    if n == 0:
        return config.fallback_center

    third = n // 3
    if third == 0:
        v = int(abs(sum(features))) % 10 or 10
        return (v, v, v)

    segs = [features[:third], features[third:2*third], features[2*third:]]

    def calc(seg: List[float]) -> int:
        mean = sum(seg) / len(seg)
        var = sum((x - mean) ** 2 for x in seg) / len(seg)
        sign_bit = 0 if mean >= 0 else 1
        v_bucket = min(config.variance_bucket_max, int(var * config.variance_scale))
        return (v_bucket * 2 + sign_bit) % 10 or 10

    d = tuple(calc(s) for s in segs)
    if d == (0, 0, 0):
        return config.fallback_center
    return d


def causal_steer(
    state: Tuple[int, int, int],
    config: PTPPConfig = None,
) -> Tuple[str, int, Tuple[int, int, int]]:
    """
    因果诊断 + 反向偏置计算。
    返回 (status, consensus, offset)。
    - status: "PASS" 或 "WARN"
    - consensus: (d1*3 + d2*5 + d3*7) % 10
    - offset: PASS 时为 (0,0,0)；WARN 时把 d3 补到 target_consensus。
    """
    if config is None:
        config = PTPPConfig()

    d1, d2, d3 = state
    consensus = (d1 * 3 + d2 * 5 + d3 * 7) % 10

    if consensus >= config.pass_threshold:
        return "PASS", consensus, (0, 0, 0)

    target = config.pass_threshold + 1
    diff = (target - consensus) % 10
    return "WARN", consensus, (0, 0, diff)


def ptpp_guardrail(features: List[float], config: PTPPConfig = None) -> Dict[str, any]:
    """一站式接口：投影 → 诊断 → 干预。"""
    if config is None:
        config = PTPPConfig()

    state = hash_project_float_to_small_model(features, config)
    status, consensus, offset = causal_steer(state, config)

    if status == "PASS":
        return {"status": "PASS", "state": state, "consensus": consensus, "action": "放行"}

    new_state = tuple((state[i] + offset[i]) % 10 or 10 for i in range(3))
    _, new_consensus, _ = causal_steer(new_state, config)
    return {
        "status": "INTERVENE",
        "original_state": state,
        "original_consensus": consensus,
        "offset": offset,
        "fixed_state": new_state,
        "fixed_consensus": new_consensus,
        "action": "已执行纯整数代数纠偏",
    }


if __name__ == "__main__":
    cfg = PTPPConfig()
    print("=" * 60)
    print("Polaris PTPP v1.1 自测")
    print("=" * 60)

    tests = {
        "v15原id1 正常(全正小值)": [0.5,0.2,0.8,0.4,0.1,0.7,0.3,0.6,0.9],
        "v15原id3 幻觉(乱跳大值)": [-0.9,0.8,-0.7,0.9,-0.8,0.7,-0.9,0.8,-0.6],
        "v15反例1 乱跳小值":       [0.5,-0.2,0.8,-0.4,0.1,-0.7,0.3,-0.6,0.9],
        "v15反例2 全正大值":       [0.9,0.8,0.7,0.9,0.8,0.7,0.9,0.8,0.6],
    }
    for name, f in tests.items():
        r = ptpp_guardrail(f, cfg)
        print(f"  {name}: state={r.get('state', r.get('original_state'))} "
              f"consensus={r.get('consensus', r.get('original_consensus'))} "
              f"status={r['status']}")
