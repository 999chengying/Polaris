# -*- coding: utf-8 -*-
# Copyright (c) 2026 999chengying / Polaris Project
# Licensed under the Apache License, Version 2.0

class HexagramGenerator:
    def __init__(self):
        pass

    def _map_values(self, raw_vectors):
        # 防 5 映射：1~4保持，5~8各加1
        mapped = {}
        for k, v in raw_vectors.items():
            if v >= 5 and v <= 8:
                mapped[k] = v + 1
            else:
                mapped[k] = v
        return mapped

    def _format_bin(self, yao_list):
    """
    附录 D 规范：6 位字符串，最右为初爻。
    输入 yao_list 为 [初, 二, 三, 四, 五, 上]（从下到上）。
    输出为 上六 上五 上四 下三 下二 初（从右到左读）。
    """
    return "".join(str(x) for x in reversed(yao_list))

    def analyze_hexagram(self, raw_vectors):
        v = self._map_values(raw_vectors)
        
        four_orthodox = v["Who"] + v["Where"] + v["What"] + v["Why"]
        four_dimensions = v["When"] + v["How"] + v["Context"] + v["How_much"]
        heaven_earth = v["Who"] + v["Where"]
        water_fire = v["What"] + v["Why"]
        thunder_wind = v["When"] + v["How"]
        mountain_lake = v["Context"] + v["How_much"]
        total_sum = sum(v.values())
        
        yao = []
        yao.append(1 if total_sum >= 40 else 0)
        yao.append(1 if four_orthodox > 20 else 0)
        yao.append(1 if four_dimensions <= 20 else 0)
        yao.append(1 if four_orthodox > four_dimensions else 0)
        yao.append(1 if heaven_earth >= water_fire else 0)
        yao.append(1 if thunder_wind > mountain_lake else 0)
        
        ben_bin = self._format_bin(yao)

        diffs = [
            abs(total_sum - 40),
            abs(four_orthodox - 20),
            abs(four_dimensions - 20),
            abs(four_orthodox - four_dimensions),
            abs(heaven_earth - water_fire),
            abs(thunder_wind - mountain_lake)
        ]
        
        min_diff = min(diffs)
        moving_lines = []
        if min_diff <= 2: 
            for i in range(6):
                if diffs[i] == min_diff:
                    moving_lines.append(i)
                    
        zhi_yao = yao.copy()
        for i in moving_lines:
            zhi_yao[i] = 1 - zhi_yao[i]
        zhi_bin = self._format_bin(zhi_yao) if moving_lines else None
        
        hu_yao = [yao[1], yao[2], yao[3], yao[2], yao[3], yao[4]]
        hu_bin = self._format_bin(hu_yao)
        
        cuo_bin = ""
        for c in ben_bin:
            if c == "0":
                cuo_bin += "1"
            else:
                cuo_bin += "0"
                
        zong_bin = ben_bin[::-1]
        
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
