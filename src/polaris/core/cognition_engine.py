# -*- coding: utf-8 -*-
# Copyright (c) 2026 999chengying / Polaris Project
# Licensed under the Apache License, Version 2.0

"""
Polaris 九宫重排与战术推演引擎 v3.0 (主要矛盾开方版)
不仅寻找最特异的受力主轴，更能针对轴的两端强弱，给出极其具体的破局战术。
"""

class CognitionEngine:
    def __init__(self):
        self.axes = [
            {"name": "天地轴 (环境vs主体)", "p1": "Where(坤)", "p2": "Who(乾)", 
             "desc": "天时地利与主导力量的对抗"},
            {"name": "雷风轴 (时机vs手段)", "p1": "How(巽)", "p2": "When(震)", 
             "desc": "节奏的爆发力与执行的渗透力"},
            {"name": "水火轴 (客体vs动机)", "p1": "What(离)", "p2": "Why(坎)", 
             "desc": "表象的显化与隐藏的深渊"},
            {"name": "山泽轴 (约束vs代价)", "p1": "How_much(兑)", "p2": "Context(艮)", 
             "desc": "收益的折损与客观环境的限制"}
        ]

    def analyze_and_advise(self, vectors):
        print("=" * 60)
        print("🧠 Polaris 九宫重排与战术推演报告 (主要矛盾开方版)")
        print("=" * 60)
        
        vals = {
            "Where(坤)": vectors.get("Where", 5), "Who(乾)": vectors.get("Who", 5),
            "How(巽)": vectors.get("How", 5), "When(震)": vectors.get("When", 5),
            "What(离)": vectors.get("What", 5), "Why(坎)": vectors.get("Why", 5),
            "How_much(兑)": vectors.get("How_much", 5), "Context(艮)": vectors.get("Context", 5)
        }

        axis_data = []
        for axis in self.axes:
            v1 = vals[axis["p1"]]
            v2 = vals[axis["p2"]]
            diff = abs(v1 - v2)
            axis_data.append({"axis": axis, "diff": diff, "v1": v1, "v2": v2})

        # 寻找最特异的轴（极差最大）
        max_axis = max(axis_data, key=lambda x: x["diff"])
        a = max_axis["axis"]
        diff = max_axis["diff"]
        v1, v2 = max_axis["v1"], max_axis["v2"]

        print("🔎 [定位主要矛盾] 最特异的受力主轴是：【{}】，极差为 {}".format(a['name'], diff))
        print("  两端极性：{}={}  <=====>  {}={}".format(a['p1'], v1, a['p2'], v2))
        print("  哲学内涵：{}\n".format(a['desc']))

        print("💊 [战术开方]")
        if diff <= 2:
            print("  当前各轴高度同频，局势属于一潭死水或高度内耗。")
            print("  -> 建议：切忌乱动！立刻切入【收集情报】模式，向外寻找破局变量。")
            return

        # 根据主要矛盾的具体维度，进行精准战术推演
        if "天地轴" in a["name"]:
            if v2 > v1:
                print("  主体强，环境弱。这是一场【逆天改命】的博弈。")
                print("  -> 建议：不要顺应现有环境，要用强大的主体意志强行开辟新天地，主动出击！")
            else:
                print("  环境强，主体弱。这是一场【蛰伏求生】的考验。")
                print("  -> 建议：木秀于林风必摧之。必须隐藏锋芒，顺应大势，借力打力。")

        elif "雷风轴" in a["name"]:
            if v1 > v2:
                print("  手段强，时机弱。这是一场【万事俱备，只欠东风】的困局。")
                print("  -> 建议：切忌盲目强攻。利用强势的手段（巽风渗透）去创造时机，迂回包抄。")
            else:
                print("  时机强，手段弱。这是一个【风口已至，手慢则无】的机会。")
                print("  -> 建议：天下武功唯快不破。立刻集结所有资源，顺势而为，借风口起飞。")

        elif "水火轴" in a["name"]:
            if v2 > v1:
                print("  动机深，表象浅。这是一场【深水静流，阴谋潜伏】的对局。")
                print("  -> 建议：所见即所得是最大的陷阱。必须深挖底层逻辑，防范暗流与圈套。")
            else:
                print("  表象盛，动机弱。这是一个【虚张声势，烈火烹油】的场面。")
                print("  -> 建议：看着很热闹，其实内核空虚。不可盲目追高，防备随时到来的退潮。")

        elif "山泽轴" in a["name"]:
            if v2 > v1:
                print("  约束大，代价小。这是一场【刀尖舔血，死磕红线】的博弈。")
                print("  -> 建议：上方有极强的政策或资源压制。极低成本的试探可以，绝不可重仓大赌。")
            else:
                print("  约束小，代价大。这是一个【高利润伴随高风险】的诱饵。")
                print("  -> 建议：环境虽然允许，但一旦失败将万劫不复。必须设立严格的止损线。")


if __name__ == "__main__":
    # 测试数据
    test_vectors = {
        "Who": 4, "What": 7, "When": 3, "Where": 2, 
        "Why": 8, "How": 6, "How_much": 2, "Context": 1
    }
    
    engine = CognitionEngine()
    engine.analyze_and_advise(test_vectors)
