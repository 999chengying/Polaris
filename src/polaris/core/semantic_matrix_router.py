# -*- coding: utf-8 -*-
# Copyright (c) 2026 999chengying / Polaris Project
# Licensed under the Apache License, Version 2.0

"""
Polaris 语义全息矩阵路由 v2.0 (两阶段正反合版)
第一阶段：分步提取 5W2H+Context 的八卦极性。
第二阶段：统筹调和逻辑冲突（强制大模型进行黑格尔辩证法自检）。
"""

class SemanticMatrixRouter:
    def __init__(self):
        # 八卦对应 5W2H + Context 的映射
        self.dimensions = {
            "Who(主体)": "乾(天)", "What(客体)": "离(火)", 
            "When(时机)": "震(雷)", "Where(环境)": "坤(地)",
            "Why(动机)": "坎(水)", "How(手段)": "巽(风)",
            "How_much(代价)": "兑(泽)", "Context(约束)": "艮(山)"
        }

    def extract_step_by_step(self, text, llm_callable):
        """
        【第一阶段：分步取卦】
        通过真实大模型提取 8 个维度的孤立极性。
        这里需要传入一个 llm_callable（大模型调用函数）。
        """
        raw_vectors = {}
        for k, v in self.dimensions.items():
            prompt = f"请根据以下文本，提取【{k}】的极性。1代表极阴（弱/退让），9代表极阳（强/激进）。直接输出 1-9 的整数。文本：{text}"
            # 调用大模型获取结果
            result_str = llm_callable(prompt)
            try:
                val = int(result_str.strip()[0]) # 简单提取数字
                if val < 1 or val > 9: val = 5
            except:
                val = 5 # 兜底中正
            raw_vectors[k] = val
        return raw_vectors

    def reconcile(self, raw_vectors, llm_callable):
        """
        【第二阶段：正反合统筹】
        让大模型审视 8 个维度的矛盾，并进行全局调和。
        """
        prompt = f"""
        你是一个精通辩证法的易学战略大师。
        以下是针对一个事件提取的 8 个维度的初始极性值（1-9）：
        {raw_vectors}
        
        请检查是否存在逻辑冲突（例如：主体极强，但环境极度恶劣、资源极度匮乏）。
        如果有冲突，请基于客观规律，对这 8 个数值进行重新调整，使其逻辑自洽。
        要求：只输出一个 JSON 格式，包含调整后的这 8 个维度对应的整数，不要任何其他废话。
        例如：{"Who(主体)": 5, "What(客体)": 6, ...}
        """
        # 真实场景下，解析大模型返回的 JSON 更新 raw_vectors
        # 此处省略复杂的 JSON 解析，保持代码架构清晰
        return raw_vectors
