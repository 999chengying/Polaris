# -*- coding: utf-8 -*-
# Copyright (c) 2026 999chengying / Polaris Project
# Licensed under the Apache License, Version 2.0

"""
Polaris 自动战略寻优沙盘 (Auto-Optimizer)
穷举所有的干预组合，寻找能化解主矛盾，且不引发系统崩溃的最优解。
"""

class AutoOptimizer:
    def __init__(self):
        # 基础本卦数据 (当前局势)
        self.ben_gua = {
            "Who": 4, "What": 7, "When": 3, "Where": 2, 
            "Why": 8, "How": 6, "How_much": 2, "Context": 1
        }
        
        # 定义四对合十体对角轴
        self.axes = [
            ("天地轴", "Where", "Who"),
            ("雷风轴", "How", "When"),
            ("水火轴", "What", "Why"),
            ("山泽轴", "How_much", "Context")
        ]

    def _evaluate(self, vectors):
        """评估当前状态，返回最大极差（衡量系统撕裂度）和主矛盾极差"""
        max_diff = 0
        main_diff = 0
        
        for name, p1, p2 in self.axes:
            v1 = vectors[p1]
            v2 = vectors[p2]
            diff = abs(v1 - v2)
            
            if diff > max_diff:
                max_diff = diff
            if name == "雷风轴": # 假设我们知道这是本次的主矛盾
                main_diff = diff
                
        return max_diff, main_diff

    def run_optimization(self):
        print("=" * 60)
        print("⚔️ Polaris 自动战略寻优沙盘 启动")
        print("=" * 60)
        print("【目标】化解雷风轴(时机vs手段)的矛盾，同时维持全局稳定(无极点崩溃)。\n")
        
        best_intervention = None
        best_score = 999
        best_state = None
        
        # 穷举干预范围：When增加1到5，What减少1到4
        for add_when in range(1, 6):
            for sub_what in range(1, 5):
                # 生成互卦
                hu_gua = self.ben_gua.copy()
                hu_gua["When"] = min(10, hu_gua["When"] + add_when)
                hu_gua["What"] = max(1, hu_gua["What"] - sub_what)
                
                max_diff, main_diff = self._evaluate(hu_gua)
                
                # 评分机制：主矛盾极差必须下降。如果系统最大撕裂度 > 6 (危险)，则淘汰！
                # 在安全性满足的前提下，主矛盾越小越好，全局越平稳越好
                if max_diff <= 5:
                    score = main_diff + max_diff * 0.5 # 综合得分
                    if score < best_score:
                        best_score = score
                        best_intervention = {"When_加": add_when, "What_减": sub_what}
                        best_state = hu_gua.copy()

        # 输出寻优结果
        if best_state:
            print("🎯 【寻优成功】找到最佳干预算子！")
            print(f"  -> 最优操作: When(时机) 增加 {best_intervention['When_加']}，What(客体) 减少 {best_intervention['What_减']}")
            print(f"  -> 干预后的【之卦状态】: {best_state}")
            
            max_diff, main_diff = self._evaluate(best_state)
            print(f"  -> 雷风轴(主矛盾)极差降为: {main_diff}")
            print(f"  -> 全局最大撕裂度(安全值<=5): {max_diff}")
            
            print("\n💊 [系统战略开方]")
            if best_intervention['When_加'] >= 4:
                print("  - 需要猛烈拉升时机（造势/外交/突发利好）。")
            else:
                print("  - 只需微调时机，代价极小，属于稳健操作。")
                
            if best_intervention['What_减'] >= 3:
                print("  - 必须强行压制当前事件的表象热度，剥离虚假繁荣。")
            else:
                print("  - 事件本质尚可，略微收拢焦点即可。")
        else:
            print("🚨 【寻优失败】没有任何单一干预能化解矛盾。系统必须执行【变阵】（错卦/综卦）或【收集情报】！")

if __name__ == "__main__":
    optimizer = AutoOptimizer()
    optimizer.run_optimization()
