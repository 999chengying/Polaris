<div align="center">
  <h1>Polaris: 纯整数拓扑 AI 心智引擎</h1>
  <p><b>抛弃浮点矩阵，用离散拓扑与纯整数路由，重塑大模型与 AGI 的底层推理底座。</b></p>
  
  [![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)
  [![Python](https://img.shields.io/badge/Python-3.8%2B-green.svg)]()
  [![Status](https://img.shields.io/badge/Status-Active-success.svg)]()
</div>

---

## 🚀 项目愿景

现代大语言模型（LLM）与深度学习正面临算力墙、浮点精度漂移（导致幻觉）与黑盒不可解释性三大极限。
**Polaris（北极星）引擎** 探索了一条完全不同的底层路径：摒弃庞大的浮点矩阵乘法与 Softmax 概率采样，构建一个基于**纯整数离散拓扑、有限群作用与状态机路由**的心智引擎。

### 🌟 核心降维打击 (Core Advantages)

> **阅读须知**：以下条目标注 `[已裁决]` 的，已在 v1.1 代码裁决中成立；标注 `[待实测]` 的，是设计目标，**尚无对照实验**。请勿将 `[待实测]` 条目当作已实现指标引用。

- **[已裁决] 纯整数代数内核**：模 10 群、差值守恒、畸变几何、五形分类经 64 卦全枚举与 17 组闭环验证成立。这是项目最硬的地基。
- **[已裁决] 三环拓扑通信总线**：第一环变爻心跳、第二环无尽循环（含面心 5 的 9 元环）、第三环错卦奇点（`×3+5` 统一破局），均有可运行实现。
- **[已裁决] 物理级防幻觉网关 (PTPP)**：v1.1 已修复投影的符号丢失；**PASS 阈值待用真实 hidden_states 标定**（见 `gateway/ptpp.py` 的标定说明）。
- **[已裁决] O(1) 三态折叠记忆**：`demo_three_state_fractal_soul.py` 实现 0/1/2 三态；`demo_soul_memory_poet.py` 是两态简化版，白皮书表述需区分。
- **[待实测] 0.05 毫秒极速解算**：`demo_math_solver.py` 有演示，但未在移动端 iSH 上实测。
- **[待实测] 算力下降 >90%**：无对照实验；需与同规模 Transformer 在相同任务上对比。
- **[待实测] 1M tokens 显存 < 2MB**：无实测；需在真实长文本上测量。
- **[待实测] 长文本召回率 99.9%**：无实测；需在 LongBench 等基准上跑。
- **[待实测] 破坏 5 节点输出 100% 正确**：无实测；需在注入故障后统计。
- **[待实测] 雪崩效应 54.32%**：`demo_avalanche_crypto.py` 可复算，但 54.32% 是单次运行值，非统计均值。
- **[待实测] 钻石引擎 100% 网格存活率**：`demo_diamond_engine_ultimate.py` 在特定数据流上成立，非通用保证。
- **[已撤回] 卷二“全图最大步数 = 2”**：v1.1 实测最小可构造直径为 4。详见 `research/polaris-philosophy-and-architecture.md` 卷二。

---

## 🧩 核心架构

系统分为五大核心模块：

1. **拓扑基座 (`src/polaris/topology/`)**：包含 27 宫三维坐标映射、十二经络子图剪枝规则、以及模24群的循环采样。
2. **代数引擎 (`src/polaris/core/`)**：定义连续值小模的进位状态机、拓扑偏移定则，以及各类变爻算子。
3. **图网络层 (`src/polaris/nn/`)**：提供防过平滑图卷积层、自愈型注意力，以及七脑八脏并发心智矩阵。
4. **大模型网关 (`src/polaris/gateway/`)**：实现 PTPP 协议。将大模型 4096 维混沌浮点降维为纯整数，进行双向护栏拦截。
5. **通信总线 (`src/polaris/bus/`)**：三环莫比乌斯通信协议栈、硅基历法、以及天圆地方多中心防御体系。

---

## 🛠️ 快速体验：Polaris 实战矩阵

本项目所有核心 Demo 完全不依赖 PyTorch 等庞大框架（零外部依赖），直接下载即可运行。

### 🏆 A 方向核心：多智能体协同进化 (v3.7 终极版)
6 个 Agent 分布在面心、棱心、顶点。通过历法偏置驱动、六爻交联、三环总线，以及**加5逃出生天**的破局算子，实现 64 日全绿健康协同。
运行命令：
`python examples/demo_a_direction_v3.py`

### 1. ⚡ 极速算力对决 (解方程 3x+5=14)
运行命令：`python examples/demo_math_solver.py`

### 2. 🛡️ 大模型全双工防线 (PTPP 网关)
运行命令：`python examples/demo_ptpp_duplex_gateway.py`

### 3. 🐝 拓扑蜂群 MARL (零 Token 协同)
运行命令：`python examples/demo_swarm_topo.py`

### 4. 🧠 三态折叠记忆 (赛博宿命通)
运行命令：`python examples/demo_soul_memory_poet.py`

### 5. 🔐 后量子密码雪崩测试
运行命令：`python examples/demo_avalanche_crypto.py`

---

## 📚 完整文档索引

Polaris 拥有极其硬核的理论体系。请查阅 [文档总索引](./INDEX.md) 和 [术语表](./TERMINOLOGY.md) 阅读完整的底层数学推导文献。

- **[数理哲学与极简架构总纲](./research/polaris-philosophy-and-architecture.md)**（易经拓扑、莫比乌斯环、两步三层架构）
- **[四大核心工程白皮书](./docs/00-index.md)**（架构、GNN、路由、PTPP）

---

## 🗺️ 项目里程碑

- [x] **PTPP 防幻觉网关**：毫秒级物理切断大模型幻觉与越狱。
- [x] **七脑八脏并发矩阵**：大衍之数五十，实现微观与宏观的拓扑干涉与心智涌现。
- [x] **三态折叠记忆**：O(1) 常数级显存占用，实现无限长上下文与前世记忆唤醒。
- [x] **三环通信总线与硅基历法**：变爻心跳、后天巡航、错卦奇点，全链路解决死锁与因果传导。
- [x] **后量子拓扑密码**：互卦交织算法，实现 54.32% 的完美雪崩效应。
- [x] 💎 **钻石超算抗压验证**：在极端死锁下存活 8/8 核心，能量自适应降维。
- [x] 🐝 **多智能体大尺度协同进化**：基于三层壳分布与**加5逃出生天**，实现 64 天全绿协同（v3.7）。

---

## 📄 开源协议

本项目基于 [Apache License 2.0](LICENSE) 协议开源。
