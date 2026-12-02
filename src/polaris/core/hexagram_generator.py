# -*- coding: utf-8 -*-
# Copyright (c) 2026 999chengying / Polaris Project
# Licensed under the Apache License, Version 2.0

"""
Polaris 六爻本卦生成器 v4.0 (薄弱点动爻推演版)
"""

class HexagramGenerator:
    def __init__(self):
        pass

    def _map_values(self, raw_vectors):
        # 防 5 映射：1~4保持，5~8各加1
        mapped = {}
        for k, v in raw_vectors.items():
            if 5 <= v <= 8:
                mapped[k] = v + 1
            else:
                mapped[k] = v
        return mapped

    def analyze_hexagram(self, raw_vectors):
        """
        接收原始极性的字典，返回包含本卦、动爻、之卦的完整分析字典。
        """
        v = self._map_values(raw_vectors)
        
        # 维度求和
        four_orthodox = v["Who"] + v["Where"] + v["What"] + v["Why"]      # 乾坤离坎
        four_dimensions = v["When"] + v["How"] + v["Context"] + v["How_much"] # 震巽艮兑
        heaven_earth = v["Who"] + v["Where"]          # 天地
        water_fire = v["What"] + v["Why"]             # 水火
        thunder_wind = v["When"] + v["How"]           # 雷风
        mountain_lake = v["Context"] + v["How_much"]  # 山泽
        total_sum = sum(v.values())
        
        # ==================== 1. 生成本卦 ====================
        yao = []
        # a. 初爻
        yao.append(1 if total_sum >= 40 else 0)
        # b. 二爻
        yao.append(1 if four_orthodox > 20 else 0)
        # c. 三爻 (依据最新规则：四维 <= 20 为阳，>20 为阴)
        yao.append(1 if four_dimensions <= 20 else 0)
        # d. 四爻
        yao.append(1 if four_orthodox > four_dimensions else 0)
        # e. 五爻
        yao.append(1 if heaven_earth >= water_fire else 0)
        # f. 六爻
        yao.append(1 if thunder_wind > mountain_lake else 0)
        
        # ==================== 2. 探测薄弱点（动爻） ====================
        # 计算各爻的“距差”，绝对值越小越容易翻转（绳在细处断）
        diffs = [
            abs(total_sum - 40),              # 初爻阈值 40
            abs(four_orthodox - 20),          # 二爻阈值 20
            abs(four_dimensions - 20),        # 三爻阈值 20
            abs(four_orthodox - four_dimensions), # 四爻对抗
            abs(heaven_earth - water_fire),   # 五爻对抗
            abs(thunder_wind - mountain_lake) # 六爻对抗
        ]
        
        # 寻找最小的距差（即最危险的薄弱点）
        min_diff = min(diffs)
        
        # 找出所有触碰最小距差的爻（可能有多个动爻），设定容差阈值为 1
        # 如果最小距差本身就大于 2，说明系统极其坚固，无动爻。
        moving_lines = []
        if min_diff <= 2: 
            for i in range(6):
                if diffs[i] == min_diff:
                    moving_lines.append(i) # i 为 0-5，对应初爻到上爻
                    
        # ==================== 3. 生成之卦 ====================
        # 复制本卦，将动爻取反
        zhi_yao = yao.copy()
        for i in moving_lines:
            zhi_yao[i] = 1 - zhi_yao[i]
            
        # ==================== 4. 拼装二进制 ====================
        # 根据最新规范：从右至左排列（最右为初爻），即 上卦 + 下卦
        def format_bin(yao_list):
            lower = "".join(str(x) for x in yao_list[0:3])
            upper = "".join(str(x) for x in yao_list[3:6])
            return upper + lower

        ben_bin = format_bin(yao)
        zhi_bin = format_bin(zhi_yao) if moving_lines else None
        
        return {
            "ben_bin": ben_bin,
            "zhi_bin": zhi_bin,
            "moving_lines": moving_lines,
            "mapped_vals": v,
            "diffs": diffs
        }
