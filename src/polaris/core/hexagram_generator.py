# -*- coding: utf-8 -*-
# Copyright (c) 2026 999chengying / Polaris Project
# Licensed under the Apache License, Version 2.0

"""
Polaris 六爻本卦生成器 v5.0 (五维全息推演版)
功能：防5映射、本卦推演、薄弱点动爻探测、之卦演变，以及互卦、错卦、综卦全息生成。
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

    def _format_bin(self, yao_list):
        """将爻列表转为规范二进制字符串（上卦+下卦，即从右至左）"""
        lower = "".join(str(x) for x in yao_list[0:3])
        upper = "".join(str(x) for x in yao_list[3:6])
        return upper + lower

    def analyze_hexagram(self, raw_vectors):
        """
        核心推演：接收原始极性的字典，返回本卦、互卦、错卦、综卦、之卦的完整分析字典。
        """
        v = self._map_values(raw_vectors)
        
        # 维度求和
        four_orthodox = v["Who"] + v["Where"] + v["What"] + v["Why"]      # 四正：乾坤离坎
        four_dimensions = v["When"] + v["How"] + v["Context"] + v["How_much"] # 四维：震巽艮兑
        heaven_earth = v["Who"] + v["Where"]          # 天地
        water_fire = v["What"] + v["Why"]             # 水火
        thunder_wind = v["When"] + v["How"]           # 雷风
        mountain_lake = v["Context"] + v["How_much"]  # 山泽
        total_sum = sum(v.values())
        
        # ==================== 1. 生成本卦 (yao 列表，索引 0-5 对应初爻到上爻) ====================
        yao = []
        yao.append(1 if total_sum >= 40 else 0)
        yao.append(1 if four_orthodox > 20 else 0)
        yao.append(1 if four_dimensions <= 20 else 0) # 依最新规则：四维和≤20为阳
        yao.append(1 if four_orthodox > four_dimensions else 0)
        yao.append(1 if heaven_earth >= water_fire else 0)
        yao.append(1 if thunder_wind > mountain_lake else 0)
        
        ben_bin = self._format_bin(yao)

        # ==================== 2. 探测薄弱点 (动爻) ====================
        diffs = [
            abs(total_sum - 40),              # 初爻
            abs(four_orthodox - 20),          # 二爻
            abs(four_dimensions - 20),        # 三爻
            abs(four_orthodox - four_dimensions), # 四爻
            abs(heaven_earth - water_fire),   # 五爻
            abs(thunder_wind - mountain_lake) # 六爻
        ]
        
        min_diff = min(diffs)
        moving_lines = []
        if min_diff <= 2: 
            for i in range(6):
                if diffs[i] == min_diff:
                    moving_lines.append(i)
                    
        # ==================== 3. 生成之卦 ====================
        zhi_yao = yao.copy()
        for i in moving_lines:
            zhi_yao[i] = 1 - zhi_yao[i]
        zhi_bin = self._format_bin(zhi_yao) if moving_lines else None
        
        # ==================== 4. 生成互卦 ====================
        # 互卦：取本卦的二三四爻为下卦，三四五爻为上卦
        # 索引：下卦取 yao[1:4]，上卦取 yao[2:5]
        hu_yao = [yao[1], yao[2], yao[3], yao[2], yao[3], yao[4]]
        hu_bin = self._format_bin(hu_yao)
        
        # ==================== 5. 生成错卦 ====================
        # 错卦：所有爻全部取反
        cuo_bin = "".join("1" if c == "0" else "0" for c in ben_bin)
        
        # ==================== 6. 生成综卦 ====================
        # 综卦：整体翻转（倒转180度）。即本卦的初爻变上爻，上爻变初爻，直接反转字符串
        zong_bin = ben_bin[::-1]
        
        # ==================== 7. 返回全息结果 ====================
        return {
            "mapped_vals": v,
            "ben_bin": ben_bin,
            "hu_bin": hu_bin,
            "cuo_bin": cuo_bin,
            "zong_bin": zong_bin,
            "zhi_bin": zhi_bin,
            "moving_lines": moving_lines,
            "diffs": diffs
        }
