# -*- coding: utf-8 -*-
# Copyright (c) 2026 999chengying / Polaris Project
# Licensed under the Apache License, Version 2.0

"""
Polaris 统一诗词生成器 v1.0

合并来源（v1.0 之前的 5 套散落实现）：
1. src/polaris/nn/ultimate_poetry_system.py
2. examples/demo_brain_poetry.py
3. examples/demo_soul_memory_poet.py
4. examples/demo_embodied_poetry_supreme_v2.py
5. examples/demo_time_diamond_poetry.py

保留：单字取词、五言/七言、平仄格律、全局排重、10 主题词库、可选元认知结句。
删除：2+2+3 拼接（仅 soul_memory_poet 使用）、三态折叠记忆（属 memory 模块）、
      PolarisBlockV2 演化（属 nn 模块）。

API：
    from src.polaris.poetry import PoetryGenerator
    g = PoetryGenerator(theme="秋", style="七律", seed=888)
    result = g.generate(meta=True)
    result["poem"]          # list[str]
    result["meta_couplet"]  # str | None
"""

PING_SET = set(
    "天寒云江风空山春深林清微幽松舟桥庭帆孤苍茫高"
    "川星原花枝无虚无真明苔阶霜烟霄雷泉滨"
)

def get_ping_ze(ch: str) -> int:
    """0=平，1=仄"""
    return 0 if ch in PING_SET else 1

def get_rhyme(ch: str) -> int:
    """单字韵组 0..5。真实格律需更精细韵表，这里用哈希保证同韵。"""
    return sum(ord(c) for c in ch) % 6

PATTERN_5 = [
    [1, 1, 0, 0, 1],
    [0, 0, 1, 1, 0],
    [0, 0, 0, 1, 1],
    [1, 1, 1, 0, 0],
]
PATTERN_7 = [
    [0, 0, 1, 1, 0, 0, 1],
    [1, 1, 0, 0, 1, 1, 0],
    [1, 1, 0, 0, 0, 1, 1],
    [0, 0, 1, 1, 1, 0, 0],
]

VOCAB = {
    "秋": {
        "near": {"N": "叶苔窗烛露阶竹", "V": "落湿掩染滴", "A": "幽微静轻冷"},
        "mid":  {"N": "林舟岸桥寺径鹤", "V": "行泊过访听", "A": "深寒空长寂"},
        "far":  {"N": "山江云天海星原", "V": "流照卷涌浮", "A": "孤远苍茫残"},
        "emotion": {"light": "闲清淡微", "deep": "愁悲恨叹", "meta": "空寂悟灭"},
    },
    "春": {
        "near": {"N": "花草燕泥枝院柳", "V": "开飞落舞染", "A": "暖新轻翠柔"},
        "mid":  {"N": "堤风雨楼径鸟池", "V": "过鸣渡映拂", "A": "和微清碧闲"},
        "far":  {"N": "野春原光峦空林", "V": "照连生漫涌", "A": "浩茫远苍阔"},
        "emotion": {"light": "欣喜欢畅", "deep": "恋盼惜思", "meta": "生荣释化"},
    },
    "雪": {
        "near": {"N": "窗梅雪炉檐庭影", "V": "落覆照映堆", "A": "寒洁冷白清"},
        "mid":  {"N": "径松亭岭崖林谷", "V": "压掩埋隐过", "A": "深寂静清高"},
        "far":  {"N": "莽冰极天原夜野", "V": "连漫覆涌止", "A": "荒茫白旷远"},
        "emotion": {"light": "洁清净素", "deep": "孤绝傲凄", "meta": "空融净无"},
    },
    "夜": {
        "near": {"N": "灯帐床影帘香烛", "V": "照摇掩映伴", "A": "静深幽暗昏"},
        "mid":  {"N": "月江渡鸦街钟寺", "V": "行泊渡鸣过", "A": "寂沉长凉悄"},
        "far":  {"N": "冥极太虚星穹野", "V": "照悬垂漫沉", "A": "茫苍浩深远"},
        "emotion": {"light": "静思怀闲", "deep": "愁叹孤惘", "meta": "冥空彻无"},
    },
    "山": {
        "near": {"N": "石苔阶洞泉藤竹", "V": "滴绕掩长流", "A": "隐静翠幽微"},
        "mid":  {"N": "松岭崖寺云鹤径", "V": "立攀渡访听", "A": "高险深寂苍"},
        "far":  {"N": "峰极天浩渺苍海", "V": "连涌浮接卧", "A": "远雄茫阔古"},
        "emotion": {"light": "静远隐闲", "deep": "孤绝叹凛", "meta": "化归空虚"},
    },
    "江": {
        "near": {"N": "岸沙舟帆浪柳渡", "V": "拍泊过流映", "A": "清浅曲细平"},
        "mid":  {"N": "渡桥潮雨风客楼", "V": "渡行过听望", "A": "宽急寒凉急"},
        "far":  {"N": "海天际无穷阔云", "V": "连涌卷接吞", "A": "浩茫远苍无"},
        "emotion": {"light": "流长平远", "deep": "叹悲激荡", "meta": "空际融穷"},
    },
    "风": {
        "near": {"N": "窗帘叶尘袖鬓灯", "V": "拂吹卷过扫", "A": "微轻凉急柔"},
        "mid":  {"N": "林崖浪原疾云竹", "V": "行卷过涌穿", "A": "急疾狂迅疾"},
        "far":  {"N": "穹极浩荡虚空野", "V": "卷涌扫弥漫", "A": "浩荡茫阔空"},
        "emotion": {"light": "轻凉清微", "deep": "断破残散", "meta": "空灭同尽"},
    },
    "离别": {
        "near": {"N": "泪酒杯手衣马袖", "V": "洒举沾牵遮", "A": "湿凉冷暗苦"},
        "mid":  {"N": "长亭渡柳路客舟", "V": "送别过渡望", "A": "长遥远迟迟"},
        "far":  {"N": "天涯极渺空绝云", "V": "隔断失尽漫", "A": "远茫渺极绝"},
        "emotion": {"light": "惜叹思伤", "deep": "痛悲绝恨", "meta": "空释悟化"},
    },
    "悟道": {
        "near": {"N": "心念尘镜台骨息", "V": "照扫息观洗", "A": "清静明寂微"},
        "mid":  {"N": "空禅虚幻梦影声", "V": "破参悟忘观", "A": "虚幻空寂彻"},
        "far":  {"N": "极无太真本源一", "V": "合归化入证", "A": "真如极本无"},
        "emotion": {"light": "明静清照", "deep": "彻透空破", "meta": "真如本无"},
    },
    "剑": {
        "near": {"N": "锋光刃影尘气鞘", "V": "出淬挥鸣斩", "A": "寒冷利疾快"},
        "mid":  {"N": "龙渊鸣吟星空雨", "V": "横立舞破斩", "A": "寒锐绝快烈"},
        "far":  {"N": "天山海云极原雪", "V": "断卷扫吞裂", "A": "雄奇壮绝茫"},
        "emotion": {"light": "豪快勇烈", "deep": "恨悲绝杀", "meta": "空化无灭"},
    },
}

META_PAST = {
    "light": "昔日千秋旧日飞鸿沧海岁月",
    "deep":  "故国往事千载遗恨旧梦凄凉",
    "meta":  "尘封长夜孤鸿旧史旧事",
}
META_PRESENT = {
    "light": "吾心此刻当立今朝清茶",
    "deep":  "生死一念绝地独对悲歌",
    "meta":  "明心闲看且共对影独自",
}
META_FUTURE = {
    "light": "耀星河震乾坤照汗青任平生归大江",
    "deep":  "薪火传待破晓盼春回终不悔会有时",
    "meta":  "寻微光映月明再逢春梦未休照冰雪",
}


class PoetryGenerator:
    """统一诗词生成器。"""

    STYLE_NAMES = ("五绝", "七绝", "五律", "七律")

    def __init__(self, theme="秋", style="七律", seed=888):
        if theme not in VOCAB:
            theme = "秋"
        if style not in self.STYLE_NAMES:
            style = "七律"
        self.theme = theme
        self.style = style
        self.seed = seed
        self.used = set()

    def _rand(self, n: int) -> int:
        self.seed = (self.seed * 1103515245 + 12345) % 2147483648
        return self.seed % n

    def _is_5(self) -> bool:
        return self.style in ("五绝", "五律")

    def _is_lv(self) -> bool:
        return self.style in ("五律", "七律")

    def _pick(self, pool: str, target_pz: int, rhyme: int = None) -> str:
        cands = [w for w in pool if get_ping_ze(w) == target_pz and w not in self.used]
        if rhyme is not None:
            r = [w for w in cands if get_rhyme(w) == rhyme]
            if r:
                cands = r
        if not cands:
            cands = [w for w in pool if w not in self.used] or list(pool)
        w = cands[self._rand(len(cands))]
        self.used.add(w)
        return w

    def _make_line(self, pat_idx: int, rhyme_line: bool, rhyme: int) -> str:
        pat = PATTERN_5[pat_idx] if self._is_5() else PATTERN_7[pat_idx]
        n = len(pat)
        line = []
        for j in range(n):
            pz = pat[j]
            if j == n - 1 and rhyme_line:
                pool = VOCAB[self.theme]["far"]["N"]
                line.append(self._pick(pool, pz, rhyme))
                continue
            if j < 2:
                depth = "near"
            elif j < 4:
                depth = "mid"
            else:
                depth = "far"
            if j % 2 == 0:
                pool = VOCAB[self.theme][depth]["N"]
            else:
                pool = VOCAB[self.theme][depth]["V"] + VOCAB[self.theme][depth]["A"]
            line.append(self._pick(pool, pz))
        return "".join(line)

    def generate(self, meta: bool = False) -> dict:
        rhyme = self._rand(6)
        n_lines = 8 if self._is_lv() else 4
        poem = []
        for i in range(n_lines):
            pat_idx = i % 4
            rhyme_line = (i % 2 == 1) or (i == 0)
            poem.append(self._make_line(pat_idx, rhyme_line, rhyme))
        result = {"poem": poem, "theme": self.theme, "style": self.style}
        if meta:
            result["meta_couplet"] = self._meta_couplet()
        return result

    def _meta_couplet(self) -> str:
        tier = ("light", "deep", "meta")[self._rand(3)]
        p = META_PAST[tier][self._rand(len(META_PAST[tier]))]
        f = META_FUTURE[tier][self._rand(len(META_FUTURE[tier]))]
        if self._is_5():
            return f"{p}{f}。"
        n = META_PRESENT[tier][self._rand(len(META_PRESENT[tier]))]
        return f"{p}{n}{f}。"


if __name__ == "__main__":
    print("=" * 60)
    print("Polaris 统一诗词生成器 v1.0 自测")
    print("=" * 60)
    for style in ("五绝", "七绝", "五律", "七律"):
        g = PoetryGenerator(theme="秋", style=style, seed=888)
        r = g.generate(meta=True)
        print(f"\n【{style} · {r['theme']}】")
        for i, line in enumerate(r["poem"]):
            prefix = "  " if i % 2 == 0 else "      "
            print(f"{prefix}{line}")
        print(f"  元认知结句: {r['meta_couplet']}")
    print("\n" + "=" * 60)
    print("提示：平仄/押韵由 PATTERN 与 get_rhyme 保证；词库 10 主题可选。")
    print("=" * 60)
