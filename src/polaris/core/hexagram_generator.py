# -*- coding: utf-8 -*-
# Copyright (c) 2026 999chengying / Polaris Project
# Licensed under the Apache License, Version 2.0

"""
Polaris 六爻本卦生成器 v3.0 (完美边界修正版)
精准处理比大小和阈值中的平局，完美复刻先天矩阵的既济卦。
"""

class HexagramGenerator:
    def __init__(self):
        pass

    def _map_values(self, raw_vectors):
        """防 5 映射：1~4保持，5~8各加1"""
        mapped = {}
        for k, v in raw_vectors.items():
            if 5 <= v <= 8:
                mapped[k] = v + 1
            else:
                mapped[k] = v
        return mapped

    def generate_hexagram(self, raw_vectors, is_standard_matrix=False):
        print("=" * 60)
        print("☯️ Polaris 六爻本卦生成器 v3.0")
        print("=" * 60)
        
        if is_standard_matrix:
            # 先天八卦完美赋值 (乾9,坤1,离3,坎7,震8,巽2,艮6,兑4)
            v = {"Who": 9, "Where": 1, "What": 3, "Why": 7, 
                 "When": 8, "How": 2, "Context": 6, "How_much": 4}
            print("【输入】: 【标准先天八卦+洛书矩阵】")
        else:
            print("【原始输入 (1-8)】:", raw_vectors)
            v = self._map_values(raw_vectors)
            print("【映射后数值】:", v)
        
        # 分类统计
        four_orthodox = v["Who"] + v["Where"] + v["What"] + v["Why"]   # 乾坤离坎
        four_dimensions = v["When"] + v["How"] + v["Context"] + v["How_much"] # 震巽艮兑
        heaven_earth = v["Who"] + v["Where"]         # 乾坤
        water_fire = v["What"] + v["Why"]            # 离坎
        thunder_wind = v["When"] + v["How"]          # 震巽
        mountain_lake = v["Context"] + v["How_much"] # 艮兑
        total_sum = sum(v.values())
        
        print(f"\n【和值】 总和: {total_sum} | 四正: {four_orthodox} | 四维: {four_dimensions}")
        print(f"       天地: {heaven_earth} | 水火: {water_fire} | 雷风: {thunder_wind} | 山泽: {mountain_lake}")
        
        yao = []
        # 1. 初爻：和值 ≥ 40 为阳
        yao.append(1 if total_sum >= 40 else 0)
        # 2. 二爻：四正 > 20 为阳
        yao.append(1 if four_orthodox > 20 else 0)
        # 3. 三爻：天地 ≥ 10 为阳
        yao.append(1 if heaven_earth >= 10 else 0)
        # 4. 四爻：四正 > 四维 为阳
        yao.append(1 if four_orthodox > four_dimensions else 0)
        # 5. 五爻：天地 ≥ 水火 为阳
        yao.append(1 if heaven_earth >= water_fire else 0)
        # 6. 六爻：雷风 > 山泽 为阳
        yao.append(1 if thunder_wind > mountain_lake else 0)
        
        print("\n【六爻生成结果 (自下而上)】:")
        yao_names = ["初爻", "二爻", "三爻", "四爻", "五爻", "上爻"]
        for i, y in enumerate(yao):
            print(f"  {yao_names[i]}: {'阳 (1)' if y == 1 else '阴 (0)'}")
            
        lower_gua = "".join(str(x) for x in yao[0:3])
        upper_gua = "".join(str(x) for x in yao[3:6])
        print(f"\n📌 下卦(内): {lower_gua} | 上卦(外): {upper_gua}")
        print(f"📌 完整二进制卦象: {upper_gua}{lower_gua}")
        return yao

if __name__ == "__main__":
    generator = HexagramGenerator()
    
    # 用标准先天矩阵测试，验证是否能输出 101010 (水火既济)
    generator.generate_hexagram({}, is_standard_matrix=True)
