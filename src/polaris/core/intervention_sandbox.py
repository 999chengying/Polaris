# -*- coding: utf-8 -*-
# Copyright (c) 2026 999chengying / Polaris Project
# Licensed under the Apache License, Version 2.0

"""
Polaris 干预推演沙盘 (Intervention Sandbox)
将“互卦”定义为“主动施加控制输入的干预向量”，推演系统状态的重构。
"""

class InterventionEngine:
    def __init__(self):
        # 当前本卦（基于之前提取的数据）
        self.ben_gua = {
            "Who": 4, "What": 7, "When": 3, "Where": 2, 
            "Why": 8, "How": 6, "How_much": 2, "Context": 1
        }

    def apply_intervention(self, interventions):
        """
        施加干预，生成互卦状态（潜藏的变化）
        interventions: 字典，例如 {"When": 5, "What": -4} 代表将 When 加上5，What 减去4
        """
        print("=" * 60)
        print("🛠️ Polaris 干预推演沙盘启动")
        print("=" * 60)
        print("【当前本卦状态】: ", self.ben_gua)
        print(f"【拟施加的干预算子】: {interventions}")
        
        # 复制一份作为互卦的基底
        hu_gua = self.ben_gua.copy()
        
        for key, change in interventions.items():
            if key in hu_gua:
                old_val = hu_gua[key]
                new_val = old_val + change
                # 纯整数模10校验 (确保在 1-10 范围内)
                if new_val > 10: new_val -= 10
                if new_val <= 0: new_val += 10
                
                hu_gua[key] = new_val
                print(f"  -> 维度【{key}】: {old_val} 施加({change}) -> 演化为 {new_val}")
        
        print("\n【生成互卦（干预后状态）】: ", hu_gua)
        return hu_gua

    def analyze_evolution(self, hu_gua):
        """分析干预后的新格局（即预测之卦的未来）"""
        print("\n" + "=" * 60)
        print("🔮 [推演之卦：干预后的未来格局]")
        print("=" * 60)
        
        # 重新评估四对体对角线（合十对立拉扯）
        axes = [
            ("天地轴(环境vs主体)", "Where", "Who"),
            ("雷风轴(时机vs手段)", "How", "When"),
            ("水火轴(客体vs动机)", "What", "Why"),
            ("山泽轴(约束vs代价)", "How_much", "Context")
        ]

        for name, p1, p2 in axes:
            v1 = hu_gua[p1]
            v2 = hu_gua[p2]
            diff = abs(v1 - v2)
            print(f"  【{name}】: {v1} vs {v2} | 极差: {diff}")
            
            if diff <= 1:
                print("    -> 🌀 高度同频。")
            elif diff >= 6:
                print("    -> 🚨 极度撕裂！")
            else:
                print("    -> ✅ 动态制衡。")

if __name__ == "__main__":
    engine = InterventionEngine()
    
    # 兄台的绝妙战术：通过外交手段（+5）拉升时机（When 3 -> 8）
    # 同时，显化客体（What 7 - 4 = 3），将虚浮的火压一压，变成真实的情报与焦点。
    interventions = {
        "When": 5,   # 时机 3 + 5 = 8（震雷爆发）
        "What": -4   # 客体 7 - 4 = 3（离火内敛，聚焦核心）
    }
    
    # 1. 生成互卦（干预）
    hu_gua = engine.apply_intervention(interventions)
    
    # 2. 推演之卦（看未来格局）
    engine.analyze_evolution(hu_gua)
