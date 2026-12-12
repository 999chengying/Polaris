# -*- coding: utf-8 -*-
# Copyright (c) 2026 999chengying / Polaris Project
# Licensed under the Apache License, Version 2.0

"""
Polaris 时间演化算子 (Time Evolution Operator)
核心引擎：阴阳定位 -> 阶段判定 -> 最优推力计算 -> 演化 -> 之卦推演
"""

class PolarisTimeOperator:
    def __init__(self):
        # 阴链：1(元)->2(亨)->4(利)->7(贞)
        self.yin_chain = {"Where": 1, "How": 2, "How_much": 4, "Why": 7}
        # 阳链：8(元)->3(亨)->9(利)->6(贞)
        self.yang_chain = {"When": 8, "What": 3, "Who": 9, "Context": 6}
        
        # 推力库
        self.smooth_pushes = [1, 2, 3, 4] # 平滑累加
        self.shock_pushes = [-6, -8]      # 震荡减损

    def _map_values(self, raw_vectors):
        """防 5 映射"""
        return {k: v + 1 if 5 <= v <= 8 else v for k, v in raw_vectors.items()}

    def _calc_yao_diffs(self, raw_vectors):
        """核心：计算 6 爻距阈值的极差，寻找动爻"""
        v = self._map_values(raw_vectors)
        fo = v["Who"] + v["Where"] + v["What"] + v["Why"]
        fd = v["When"] + v["How"] + v["Context"] + v["How_much"]
        he = v["Who"] + v["Where"]
        wf = v["What"] + v["Why"]
        tw = v["When"] + v["How"]
        ml = v["Context"] + v["How_much"]
        ts = sum(v.values())
        
        diffs = [
            abs(ts - 40), abs(fo - 20), abs(fd - 20), 
            abs(fo - fd), abs(he - wf), abs(tw - ml)
        ]
        min_diff = min(diffs)
        moving = [i for i, d in enumerate(diffs) if d == min_diff and d <= 2]
        return min_diff, moving

    def _format_bin(self, yao_list):
    """
    附录 D 规范：6 位字符串，最右为初爻。
    输入 yao_list 为 [初, 二, 三, 四, 五, 上]（从下到上）。
    输出为 上六 上五 上四 下三 下二 初（从右到左读）。
    """
    return "".join(str(x) for x in reversed(yao_list))  

    def _gen_ben_yao(self, raw_vectors):
        """生成本卦 6 爻"""
        v = self._map_values(raw_vectors)
        fo = v["Who"] + v["Where"] + v["What"] + v["Why"]
        fd = v["When"] + v["How"] + v["Context"] + v["How_much"]
        he = v["Who"] + v["Where"]
        wf = v["What"] + v["Why"]
        tw = v["When"] + v["How"]
        ml = v["Context"] + v["How_much"]
        ts = sum(v.values())
        
        yao = []
        yao.append(1 if ts >= 40 else 0)
        yao.append(1 if fo > 20 else 0)
        yao.append(1 if fd <= 20 else 0)
        yao.append(1 if fo > fd else 0)
        yao.append(1 if he >= wf else 0)
        yao.append(1 if tw > ml else 0)
        return yao

    def locate_phase(self, raw_vectors, chain_type):
        """二维正交阶段定位"""
        chain_map = self.yin_chain if chain_type == "YIN" else self.yang_chain
        vals = [raw_vectors.get(k, 0) for k in chain_map.keys()]
        avg_val = sum(vals) / 4.0
        
        if chain_type == "YIN":
            is_first_half = avg_val <= 3.0
            is_yang_pol = sum(1 for v in vals if v % 2 != 0) >= 2
            if is_first_half and is_yang_pol: return 1
            elif is_first_half and not is_yang_pol: return 2
            elif not is_first_half and not is_yang_pol: return 4
            else: return 7
        else:
            is_first_half = avg_val <= 7.0
            is_yang_pol = sum(1 for v in vals if v % 2 != 0) >= 2
            if is_first_half and not is_yang_pol: return 8
            elif is_first_half and is_yang_pol: return 3
            elif not is_first_half and is_yang_pol: return 9
            else: return 6

    def evolve(self, raw_vectors, chain_type):
        """核心演化流水线"""
        print("=" * 65)
        print(f"🌌 Polaris 时间演化算子启动 | 初始定性: {chain_type}链")
        print("=" * 65)
        
        # 1. 阶段定位
        phase = self.locate_phase(raw_vectors, chain_type)
        print(f"📍 [阶段定位] 锁定节点: {phase}期")
        
        # 2. 找出阵营中的极值点（突破口）
        chain_map = self.yin_chain if chain_type == "YIN" else self.yang_chain
        max_key = max(chain_map, key=lambda k: raw_vectors[k])
        min_key = min(chain_map, key=lambda k: raw_vectors[k])
        
        # 3. 择优：全量搜索平滑与震荡算子
        best_push = 0
        best_target = None
        best_min_diff = 999
        
        # 构造候选：分别尝试给最大值和最小值施加各类推力
        for target in [max_key, min_key]:
            for p in self.smooth_pushes + self.shock_pushes:
                test_vec = raw_vectors.copy()
                new_val = test_vec[target] + p
                if new_val > 10: new_val -= 10
                if new_val <= 0: new_val += 10
                test_vec[target] = new_val
                
                min_diff, moving = self._calc_yao_diffs(test_vec)
                if min_diff < best_min_diff:
                    best_min_diff = min_diff
                    best_push = p
                    best_target = target
                    best_vec = test_vec.copy()
                    best_moving = moving
                    
        print(f"🔎 [求变择优] 发现最优突变路径: 对【{best_target}】施加推力【{best_push}】")
        print(f"  -> 突变后矩阵: {best_vec}")
        print(f"  -> 最小极差: {best_min_diff} (引发动爻: {best_moving})")
        
        # 4. 生成卦象
        ben_yao = self._gen_ben_yao(raw_vectors)
        ben_bin = self._format_bin(ben_yao)
        
        zhi_yao = ben_yao.copy()
        for i in best_moving:
            zhi_yao[i] = 1 - zhi_yao[i]
        zhi_bin = self._format_bin(zhi_yao) if best_moving else None
        
        print("-" * 65)
        print(f"👑 本卦 (当前现状): {ben_bin}")
        print(f"🚀 之卦 (未来演变): {zhi_bin if zhi_bin else '无动爻'}")
        
        return ben_bin, zhi_bin

if __name__ == "__main__":
    # 测试美伊局势
    base_vectors = {"Who": 7, "What": 6, "When": 3, "Where": 4, "Why": 6, "How": 5, "How_much": 8, "Context": 7}
    operator = PolarisTimeOperator()
    operator.evolve(base_vectors, "YIN")
