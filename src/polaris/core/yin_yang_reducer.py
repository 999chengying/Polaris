# -*- coding: utf-8 -*-
# Copyright (c) 2026 999chengying / Polaris Project
# Licensed under the Apache License, Version 2.0

"""
Polaris 阴阳归元律 v2.0 (严格遵循从右至左书写规范)
将 6 爻状态，通过得位与合并规则，降维压缩为三爻卦，判定宏观阴阳极性。
"""

class YinYangReducer:
    def __init__(self):
        # 定义阳位：初(索引0)、三(索引2)、五(索引4)
        # 定义阴位：二(索引1)、四(索引3)、上(索引5)
        self.yang_positions = [0, 2, 4]

    def reduce_hexagram(self, binary_str):
        """
        输入：符合规范的 6 位二进制字符串（如 "010101"），最右侧为初爻。
        输出：新三爻二进制字符串（如 "111"）、最终阴阳极性、推导过程。
        """
        if len(binary_str) != 6 or not all(c in '01' for c in binary_str):
            raise ValueError("输入必须是 6 位 0/1 字符串！")

        print("=" * 50)
        print(f"☯️ 接收六爻卦象: 【{binary_str}】 (从左至右: 上、五、四、三、二、初)")
        
        # 内部转换：为了便于按“初->上”的自然顺序遍历，将字符串反转
        # 反转后 yao_list 的索引 0-5 正好对应 初爻到上爻
        yao_list = [int(c) for c in binary_str[::-1]]
        print(f"🔍 内部展开(初->上): {yao_list}")

        new_3_yao = []
        
        # 遍历合并：i=0 是(初,二)，i=1 是(三,四)，i=2 是(五,上)
        for i in range(3):
            yao_lower = yao_list[i*2]      # 比如初爻
            yao_upper = yao_list[i*2 + 1]  # 比如二爻
            
            pos_lower = i*2 in self.yang_positions
            pos_upper = i*2 + 1 in self.yang_positions
            
            print(f"\n  ➡️ 合并第 {i+1} 组: 下爻(值{yao_lower}, 位{'阳' if pos_lower else '阴'}) + 上爻(值{yao_upper}, 位{'阳' if pos_upper else '阴'})")

            if yao_lower == yao_upper:
                # 规则四：属性相同，取相同属性
                merged_val = yao_lower
                print(f"    -> 属性相同(均为{yao_lower})，直接取 {merged_val}")
            else:
                # 规则四：属性不同，判定得位情况
                # 得位：阳爻(1)在阳位(True) 或 阴爻(0)在阴位(False)
                lower_de = (yao_lower == 1 and pos_lower == True) or (yao_lower == 0 and pos_lower == False)
                upper_de = (yao_upper == 1 and pos_upper == True) or (yao_upper == 0 and pos_upper == False)
                
                if lower_de and upper_de:
                    merged_val = 1
                    print(f"    -> 属性不同，且双双【得位】，取阳 (1)")
                else:
                    merged_val = 0
                    print(f"    -> 属性不同，且双双【不得位】，取阴 (0)")
            
            new_3_yao.append(merged_val)

        # 规则五：三爻卦阴阳属性判定
        # 阳爻总数(即1的个数)为奇数 -> 阳卦；阴爻总数(0的个数)为奇数 -> 阴卦
        yang_count = sum(new_3_yao)
        yin_count = 3 - yang_count
        
        if yang_count % 2 != 0:
            final_polarity = "阳卦（成数卦）"
        else:
            final_polarity = "阴卦（生数卦）"

        # 拼接新的三爻卦字符串（遵循规范：从左至右 上中下，即内部列表反转）
        new_binary_str = "".join(str(x) for x in new_3_yao[::-1])

        print("\n" + "=" * 50)
        print(f"✨ [新三爻卦] 二进制: {new_binary_str} (上{new_3_yao[2]}、中{new_3_yao[1]}、下{new_3_yao[0]})")
        print(f"🎯 [最终阴阳判定] 阳爻数:{yang_count}, 阴爻数:{yin_count} -> 结论: 【{final_polarity}】")
        
        return new_binary_str, final_polarity

if __name__ == "__main__":
    reducer = YinYangReducer()
    
    # 测试 1：水火既济 (最右侧初爻1，最左侧上爻0)
    # 初1(阳位)、二0(阴位)、三1(阳位)、四0(阴位)、五1(阳位)、上0(阴位)
    # 预期：全部得位，合并后为 111，阳卦。
    reducer.reduce_hexagram("010101")
    
    print("\n\n")
    
    # 测试 2：火水未济 (最右侧初爻0，最左侧上爻1)
    # 初0(阳位)、二1(阴位)、三0(阳位)、四1(阴位)、五0(阳位)、上1(阴位)
    # 预期：全部失位，合并后为 000，阴卦。
    reducer.reduce_hexagram("101010")
