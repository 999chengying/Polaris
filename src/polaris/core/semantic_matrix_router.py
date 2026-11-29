# -*- coding: utf-8 -*-
# Copyright (c) 2026 999chengying / Polaris Project
# Licensed under the Apache License, Version 2.0

"""
Polaris 全息语义矩阵路由 v2.1 (两阶段正反合防失真版)
核心目的：将长文本提取为 8 个维度的纯整数极性（1-4, 6-9），彻底剔除太极态5。
"""

import json
import re

class SemanticMatrixRouter:
    def __init__(self):
        self.dimensions = {
            "Who(主体)": "乾(天)", "What(客体)": "离(火)", 
            "When(时机)": "震(雷)", "Where(环境)": "坤(地)",
            "Why(动机)": "坎(水)", "How(手段)": "巽(风)",
            "How_much(代价)": "兑(泽)", "Context(约束)": "艮(山)"
        }

    def _extract_json(self, text):
        match = re.search(r'\{.*\}', text, re.DOTALL)
        if match:
            try: return json.loads(match.group())
            except: pass
        return None

    def _clean_vectors(self, vectors):
        """本地硬核清洗：强制干掉 5，并确保在 1-9 范围内"""
        cleaned = {}
        for k in self.dimensions.keys():
            val = vectors.get(k, 5) # 兜底
            
            # 如果大模型吐了非整数，或者超出了边界
            if not isinstance(val, int) or val < 1 or val > 9:
                val = 6 
                
            # 核心：干掉太极态 5！强制偏向 6（阳）或 4（阴）
            if val == 5:
                val = 6 # 默认强制拉向阳性做功
                
            cleaned[k] = val
        return cleaned

    def extract_step_by_step(self, text, llm_callable):
        prompt = f"""
        请阅读以下文本，提取 5W2H+Context 这 8 个维度的极性。
        规则：必须是 1-9 的整数。1代表极弱/退让/匮乏，9代表极强/激进/充盈。
        【绝对警告】：禁止输出数字 5！必须在 1-4 或 6-9 之间二选一。
        8个维度：Who, What, When, Where, Why, How, How_much, Context。
        只输出 JSON 格式。
        文本：{text}
        """
        res = llm_callable(prompt)
        vectors = self._extract_json(res)
        
        if not vectors:
            # 彻底失败则返回全太极态偏移
            return self._clean_vectors({})
            
        return self._clean_vectors(vectors)

    def reconcile(self, raw_vectors, llm_callable):
        prompt = f"""
        你是一个精通辩证法的易学大师。
        以下是针对刚才文本提取的 8 个维度初始极性：
        {json.dumps(raw_vectors, ensure_ascii=False)}
        
        请检查是否存在逻辑冲突（例如：主体极强9，但环境极度恶劣1）。
        如果有冲突，请调整数值使其逻辑自洽。
        【绝对警告】：禁止输出 5！必须在 1-4 或 6-9 之间取值，杜绝和稀泥。
        只输出 JSON 格式。
        """
        res = llm_callable(prompt)
        vectors = self._extract_json(res)
        
        if not vectors:
            return raw_vectors
            
        return self._clean_vectors(vectors)
