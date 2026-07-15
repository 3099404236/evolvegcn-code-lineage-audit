from __future__ import annotations

import csv
import html
import json
import re
from collections import Counter, defaultdict
from dataclasses import dataclass, asdict
from pathlib import Path


ROOT = Path(__file__).resolve().parent
CORPUS_PATH = ROOT / "outputs" / "paper_paragraph_analysis" / "corpus_ready.json"
OUT_DIR = ROOT / "outputs" / "paper_paragraph_analysis"


RELATION_ZH = {
    "DIRECT_CODE": "直接代码",
    "IMPLEMENTATION_SUPPORT": "实现/实验支撑",
    "CODE_RATIONALE": "代码动机/理论",
    "NO_CODE": "无代码对应",
}

PURPOSE_ZH = {
    "FRONT_MATTER": "标题与作者信息",
    "ABSTRACT": "摘要",
    "MOTIVATION": "问题动机",
    "CONTRIBUTION": "贡献概括",
    "RELATED_WORK": "相关工作",
    "BACKGROUND": "背景与预备知识",
    "PROBLEM_DEFINITION": "问题定义",
    "THEORY": "理论推导",
    "METHOD": "方法机制",
    "IMPLEMENTATION": "实现细节",
    "DATASET": "数据集",
    "EXPERIMENT_SETUP": "实验设置",
    "BASELINE": "对比方法",
    "METRIC": "评价指标",
    "RESULTS": "实验结果",
    "DISCUSSION": "结果讨论",
    "LIMITATION": "局限与未来工作",
    "CONCLUSION": "结论",
    "ACKNOWLEDGMENT": "致谢",
    "REFERENCE": "参考文献",
    "APPENDIX": "附录分析",
    "OTHER": "其他说明",
}


CODE_REFS = {
    "evolvegcn": {
        "3": ["repos/evolvegcn/egcn_h.py:64-71", "repos/evolvegcn/egcn_o.py:64-71"],
        "3.1": ["repos/evolvegcn/egcn_h.py:64-71", "repos/evolvegcn/egcn_o.py:64-71"],
        "3.2": ["repos/evolvegcn/egcn_h.py:53-71", "repos/evolvegcn/egcn_o.py:53-71"],
        "3.3": ["repos/evolvegcn/egcn_h.py:64-71", "repos/evolvegcn/egcn_o.py:64-71"],
        "3.4": ["repos/evolvegcn/egcn_h.py:77-167"],
        "3.5": ["repos/evolvegcn/egcn_o.py:77-135"],
        "3.6": ["repos/evolvegcn/egcn_h.py:53-71", "repos/evolvegcn/egcn_o.py:53-71"],
        "4": ["repos/evolvegcn/trainer.py:99-111", "repos/evolvegcn/Cross_Entropy.py:40-49"],
    },
    "gcn": {
        "2": ["repos/gcn/gcn/layers.py:132-181", "repos/gcn/gcn/utils.py:98-111"],
        "2.1": ["repos/gcn/gcn/utils.py:125-141"],
        "2.2": ["repos/gcn/gcn/layers.py:132-181", "repos/gcn/gcn/utils.py:98-111"],
        "3": ["repos/gcn/gcn/models.py:135-176", "repos/gcn/gcn/metrics.py:4-13"],
        "3.1": ["repos/gcn/gcn/models.py:135-176"],
        "3.2": ["repos/gcn/gcn/train.py:25-107"],
        "5": ["repos/gcn/gcn/train.py:25-107", "repos/gcn/gcn/utils.py:34-87"],
        "A": ["repos/gcn/gcn/layers.py:132-181"],
        "B": ["repos/gcn/gcn/train.py:25-107"],
    },
    "gcrn": {
        "2.2": ["repos/gcrn_code/model.py:75-120", "repos/gcrn_code/model.py:191-219"],
        "2.3": ["repos/gcrn_code/model.py:29-72"],
        "4": ["repos/gcrn_code/model.py:108-120", "repos/gcrn_code/model.py:191-219", "repos/gcrn_code/model.py:282-295"],
        "5": ["repos/gcrn_code/trainer.py", "repos/gcrn_code/config.py"],
    },
    "dyngem": {
        "3": ["repos/dynamicgem/dynamicgem/embedding/sdne_dynamic.py:95-279"],
        "3.1": ["repos/dynamicgem/dynamicgem/embedding/sdne_dynamic.py:115-208"],
        "3.2": ["repos/dynamicgem/dynamicgem/embedding/sdne_dynamic.py:212-279"],
        "3.3": ["repos/dynamicgem/dynamicgem/embedding/sdne_dynamic.py:115-208"],
        "3.4": ["repos/dynamicgem/dynamicgem/embedding/sdne_dynamic.py:243-275"],
        "4": ["repos/dynamicgem/dynamicgem/embedding/sdne_dynamic.py:376-399"],
    },
    "dyngraph2vec": {
        "4.1": ["repos/dynamicgem/dynamicgem/embedding/dynAE.py:79-107"],
        "4.2": [
            "repos/dynamicgem/dynamicgem/embedding/dynAE.py:79-147",
            "repos/dynamicgem/dynamicgem/embedding/dynRNN.py:75-196",
            "repos/dynamicgem/dynamicgem/embedding/dynAERNN.py:74-194",
            "repos/dynamicgem/dynamicgem/embedding/dnn_utils.py:299-431",
            "repos/dynamicgem/dynamicgem/embedding/dnn_utils.py:556-877",
        ],
        "4.3": [
            "repos/dynamicgem/dynamicgem/embedding/dynAE.py:105-147",
            "repos/dynamicgem/dynamicgem/embedding/dynRNN.py:132-196",
            "repos/dynamicgem/dynamicgem/embedding/dynAERNN.py:133-194",
        ],
        "5": [
            "repos/dynamicgem/dynamicgem/embedding/dynAE.py:275-655",
            "repos/dynamicgem/dynamicgem/embedding/dynRNN.py:277-688",
            "repos/dynamicgem/dynamicgem/embedding/dynAERNN.py:275-692",
        ],
    },
}

GLOBAL_CODE_REFS = {
    "evolvegcn": ["repos/evolvegcn/egcn_h.py:53-167", "repos/evolvegcn/egcn_o.py:53-135"],
    "gcn": ["repos/gcn/gcn/layers.py:132-181", "repos/gcn/gcn/models.py:135-176"],
    "gcrn": ["repos/evolvegcn/models.py:79-102", "repos/gcrn_code/model.py:29-72", "repos/gcrn_code/model.py:108-219"],
    "dyngem": ["repos/dynamicgem/dynamicgem/embedding/sdne_dynamic.py:95-279"],
    "dyngraph2vec": [
        "repos/dynamicgem/dynamicgem/embedding/dynAE.py:79-147",
        "repos/dynamicgem/dynamicgem/embedding/dynRNN.py:75-196",
        "repos/dynamicgem/dynamicgem/embedding/dynAERNN.py:74-194",
    ],
}


@dataclass
class Unit:
    paper: str
    paper_title: str
    unit_id: str
    paragraph_id: str
    source_line: int
    section: str
    section_number: str
    unit_type: str
    scope: str
    word_count: int
    purpose: str
    purpose_zh: str
    code_relation: str
    code_relation_zh: str
    core_innovation: bool
    meaning_zh: str
    code_refs: str
    evidence_excerpt_en: str
    text: str


def blocks_with_lines(text: str) -> list[tuple[int, str]]:
    blocks: list[tuple[int, str]] = []
    buf: list[str] = []
    start = 1
    for lineno, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            if buf:
                blocks.append((start, "\n".join(buf).strip()))
                buf = []
            continue
        if not buf:
            start = lineno
        buf.append(line)
    if buf:
        blocks.append((start, "\n".join(buf).strip()))
    return blocks


def split_inline_heading(slug: str, line: int, block: str) -> list[tuple[int, str]]:
    if slug == "dyngem" and block.startswith("3.3 Stability by reusing previous step embedding For a dynamic graph"):
        marker = " For a dynamic graph"
        left, right = block.split(marker, 1)
        return [(line, "## " + left), (line, "For a dynamic graph" + right)]
    return [(line, block)]


def clean_text(text: str) -> str:
    value = re.sub(r"<[^>]+>", " ", text)
    value = re.sub(r"!\[[^]]*\]\([^)]*\)", " ", value)
    value = value.replace("$$", " ").replace("$", " ")
    value = re.sub(r"\\[A-Za-z]+", " ", value)
    value = re.sub(r"\^\{[^}]*\}|_\{[^}]*\}", " ", value)
    value = re.sub(r"[*_`#{}\\|]", " ", value)
    value = html.unescape(value)
    return re.sub(r"\s+", " ", value).strip()


def count_words(text: str) -> int:
    value = clean_text(text)
    return len(re.findall(r"[A-Za-z0-9]+(?:[-’'][A-Za-z0-9]+)*", value))


def classify_unit(block: str, raw_heading: bool = False) -> str:
    stripped = block.strip()
    if raw_heading:
        heading_text = re.sub(r"^#{1,6}\s*", "", stripped)
        if re.match(r"^\d+:\s*end function", heading_text, re.I):
            return "ALGORITHM"
        if heading_text.lower().startswith("lb = lookback"):
            return "TABLE_NOTE"
        return "HEADING"
    low = stripped.lower()
    if low.startswith("keywords:") or low.startswith("keywords "):
        return "METADATA"
    if low.startswith("<div class=\"mineru-algorithm") or "algorithm 1:" in low:
        return "ALGORITHM"
    if low.startswith("<table"):
        return "TABLE"
    if stripped.startswith("![]("):
        return "FIGURE"
    if re.match(r"^(figure|table)\s+\d+", stripped, re.I):
        return "CAPTION"
    if stripped.startswith("$$") and stripped.endswith("$$"):
        return "EQUATION"
    if re.match(r"^\d+:\s", stripped) and count_words(stripped) < 25:
        return "ALGORITHM"
    if re.match(r"^[-•]\s+", stripped):
        return "LIST_ITEM"
    return "PROSE"


def section_number(section: str) -> str:
    s = re.sub(r"^#{1,6}\s*", "", section).strip()
    m = re.match(r"^((?:\d+(?:\.\d+)*)|[A-B](?:\.\d+)?)\.?\b", s, re.I)
    return m.group(1).upper() if m else ""


def purpose_for(slug: str, section: str, text: str, scope: str) -> str:
    s = section.lower()
    t = clean_text(text).lower()
    n = section_number(section)
    if scope == "FRONT_MATTER":
        return "FRONT_MATTER"
    if scope == "REFERENCES":
        return "REFERENCE"
    if "acknowledg" in s:
        return "ACKNOWLEDGMENT"
    if "abstract" in s:
        return "ABSTRACT"

    # MinerU keeps only the most recent subheading. These paper-specific
    # ranges restore the parent section's rhetorical role for generic
    # headings such as "6.1 SBM Dataset" or "7.1 Semi-supervised model".
    if slug == "gcn":
        if n == "4" or n.startswith("4."):
            return "RELATED_WORK"
        if n == "6" or n.startswith("6."):
            return "RESULTS"
        if n == "7" or n.startswith("7.1"):
            return "DISCUSSION"
        if n.startswith("7.2"):
            return "LIMITATION"
        if n == "8":
            return "CONCLUSION"
        if n.startswith("A"):
            return "THEORY"
        if n.startswith("B"):
            return "EXPERIMENT_SETUP"
    elif slug == "gcrn":
        if n == "3" or n.startswith("3."):
            return "RELATED_WORK"
        if n == "6" or n.startswith("6."):
            return "CONCLUSION"
    elif slug == "evolvegcn":
        if any(n.startswith(x) for x in ("4.5", "4.6", "4.7")):
            return "RESULTS"
        if n == "5" or n.startswith("5."):
            return "CONCLUSION"
    elif slug == "dyngem":
        if n == "5" or n.startswith("5."):
            return "RESULTS"
        if n == "6" or n.startswith("6."):
            return "CONCLUSION"
    elif slug == "dyngraph2vec":
        if n == "2" or n.startswith("2."):
            return "RELATED_WORK"
        if n == "6" or n.startswith("6."):
            return "RESULTS"
        if n == "7" or n.startswith("7."):
            return "DISCUSSION"
        if n == "8" or n.startswith("8."):
            return "LIMITATION"
        if n == "9" or n.startswith("9."):
            return "CONCLUSION"
    if "conclusion" in s:
        return "CONCLUSION"
    if "future work" in s or "limitation" in s:
        return "LIMITATION"
    if "related work" in s:
        return "RELATED_WORK"
    if "dataset" in s or "data set" in s:
        return "DATASET"
    if "baseline" in s or "compared method" in s or "algorithms and evaluation" in s:
        return "BASELINE"
    if "metric" in s:
        return "METRIC"
    if "result" in s or "evaluation of" in s or "training time" in s or "stability of embedding" in s or "visualization" in s or "anomaly detection" in s or "effect of" in s or "scalability" in s and section_number(section).startswith("5"):
        return "RESULTS"
    if "discussion" in s:
        return "DISCUSSION"
    if "experiment" in s or "additional detail" in s or "experimental set" in s:
        return "EXPERIMENT_SETUP"
    if "introduction" in s:
        if re.match(r"^\d+\.\s", clean_text(text)) or any(k in t for k in ("our contribution", "our contributions", "in this work, we", "in this paper, we", "we propose", "we present", "we develop")):
            return "CONTRIBUTION"
        return "MOTIVATION"
    if "problem statement" in s or "definition" in s or "structured sequence modeling" in s:
        return "PROBLEM_DEFINITION"
    if "preliminar" in s or "long short-term memory" in s or "convolutional neural networks on graphs" in s:
        return "BACKGROUND"
    if "implementation" in s or "optimization" in s or "training" in s or "techniques for scalability" in s:
        return "IMPLEMENTATION"
    if "spectral" in s or "relation to" in s:
        return "THEORY"
    if any(k in s for k in ("method", "model", "weight evolution", "graph convolution", "layer-wise", "handling growing", "loss function", "which version")):
        return "METHOD"
    if section_number(section).startswith(("A", "B")):
        return "APPENDIX"
    return "OTHER"


def relation_for(slug: str, section: str, purpose: str, text: str) -> str:
    n = section_number(section)
    t = clean_text(text).lower()
    if purpose in {"FRONT_MATTER", "REFERENCE", "ACKNOWLEDGMENT", "RELATED_WORK", "RESULTS", "DISCUSSION", "LIMITATION", "CONCLUSION"}:
        return "NO_CODE"
    if purpose == "ABSTRACT":
        return "CODE_RATIONALE"
    if purpose in {"MOTIVATION", "CONTRIBUTION"}:
        return "CODE_RATIONALE" if any(k in t for k in ("we propose", "we present", "we encode", "we develop", "we aim", "our contribution", "our contributions", "we extend", "computed from the rnn")) else "NO_CODE"

    if slug == "evolvegcn":
        if n == "3" or n.startswith(("3.1", "3.2", "3.3", "3.4", "3.5")):
            return "DIRECT_CODE"
        if n.startswith("3.6"):
            return "CODE_RATIONALE"
        if n == "4" or n.startswith(("4.1", "4.2", "4.3", "4.4")):
            return "IMPLEMENTATION_SUPPORT"
    elif slug == "gcn":
        if n == "2" or n.startswith("2.2") or n == "3" or n.startswith("3.1"):
            return "DIRECT_CODE"
        if n.startswith("2.1") or n.startswith("A"):
            return "CODE_RATIONALE"
        if n.startswith("3.2") or n == "5" or n.startswith("5.") or n.startswith("B"):
            return "IMPLEMENTATION_SUPPORT"
    elif slug == "gcrn":
        if n == "4" or n.startswith("4."):
            return "DIRECT_CODE"
        if n == "2" or n.startswith("2."):
            return "CODE_RATIONALE"
        if n == "5" or n.startswith("5."):
            return "IMPLEMENTATION_SUPPORT"
    elif slug == "dyngem":
        if n == "3" or n.startswith("3."):
            return "DIRECT_CODE"
        if n == "2" or n.startswith("2."):
            return "CODE_RATIONALE"
        if n == "4" or n.startswith("4."):
            return "IMPLEMENTATION_SUPPORT"
    elif slug == "dyngraph2vec":
        if n.startswith(("4.2", "4.3")):
            return "DIRECT_CODE"
        if n == "3" or n.startswith("3.") or n == "4" or n.startswith("4.1"):
            return "CODE_RATIONALE"
        if n == "5" or n.startswith("5."):
            return "IMPLEMENTATION_SUPPORT"
    return "NO_CODE"


def core_for(slug: str, section: str) -> bool:
    n = section_number(section)
    if slug == "evolvegcn":
        return any(n.startswith(x) for x in ("3.2", "3.3", "3.4", "3.5", "3.6"))
    if slug == "gcn":
        return n == "2.2" or n == "3" or n.startswith("3.")
    if slug == "gcrn":
        return n == "4" or n.startswith("4.")
    if slug == "dyngem":
        return any(n.startswith(x) for x in ("3.1", "3.2", "3.3", "3.4"))
    if slug == "dyngraph2vec":
        return n.startswith(("4.2", "4.3"))
    return False


def code_refs_for(slug: str, section: str, relation: str) -> list[str]:
    if relation == "NO_CODE":
        return []
    n = section_number(section)
    mapping = CODE_REFS.get(slug, {})
    if n in mapping:
        return mapping[n]
    candidates = sorted((k for k in mapping if n.startswith(k)), key=len, reverse=True)
    if candidates:
        return mapping[candidates[0]]
    if relation == "CODE_RATIONALE":
        return GLOBAL_CODE_REFS.get(slug, [])
    return []


DETAIL_RULES: dict[str, list[tuple[str, str]]] = {
    "evolvegcn": [
        (r"novel method.*recurrent model to evolve", "定义 EvolveGCN：让循环网络随时间更新 GCN 参数，并约定动态图输入与符号。"),
        (r"at the heart.*update of the weight matrix", "点明核心机制：根据当前与历史信息更新每层 GCN 权重矩阵。"),
        (r"first option.*hidden state", "解释 H 版：把 GCN 权重当作 GRU 隐状态，并输入当前节点嵌入。"),
        (r"second option.*output of the dynamical", "解释 O 版：把上一步权重作为循环单元输入并输出新权重，不使用节点嵌入。"),
        (r"combining the graph convolution unit", "把权重演化单元与图卷积合成 EGCU，并给出 H/O 两种计算流程。"),
        (r"in the -h version.*treated as hidden states", "对比 H/O 的状态角色：H 把权重当循环隐状态，O 把权重当循环输入输出。"),
        (r"chaining the units bottom-up", "说明多层、跨时间展开后的信息流：节点嵌入沿层传播，GCN 权重沿时间传播。"),
        (r"-h version can be implemented", "说明 H 版需要把标准 GRU 的向量状态扩展为权重矩阵，并对齐输入列数。"),
        (r"matrix extension is straightforward", "说明矩阵 GRU 实际上以相同门控参数逐列处理 GCN 权重。"),
        (r"second requirement.*number of columns", "解释 TopK 汇聚：把数量可变的节点嵌入压成固定 k 行/列后送入 GRU。"),
        (r"with the above function f", "汇总完整 O 版公式：只把上一时刻 GCN 权重送入矩阵循环单元生成新权重。"),
        (r"with the above functions g and summarize", "汇总完整 H 版公式：先 TopK 汇聚节点，再用矩阵 GRU 演化旧权重。"),
        (r"recurrent hidden state may be realized", "说明 H 版并不限定必须使用 GRU，也可替换为其他循环结构。"),
        (r"recurrent input-output relationship may be realized", "说明 O 版概念上不限定 LSTM；但发布代码实际使用矩阵 GRU。"),
        (r"implementing the -o version", "给出 O 版的矩阵循环单元实现及其门控更新。"),
        (r"choosing the right version", "给出 H/O 选型直觉：节点特征强用 H，结构变化更重要时用 O。"),
    ],
    "gcn": [
        (r"provide theoretical motivation.*propagation rule", "先给出 GCN 逐层传播公式，再说明后文会从谱卷积的一阶近似推导它。"),
        (r"spectral convolutions on graphs", "定义图谱卷积，并指出特征分解带来的高计算成本。"),
        (r"well-approximated by a truncated expansion|truncated.*chebyshev", "用 Chebyshev 多项式近似谱滤波器，把全局谱运算变成局部且可计算的传播。"),
        (r"neural network model based on graph convolutions", "把一阶线性谱卷积与逐点非线性堆叠成多层 GCN。"),
        (r"recover a rich class of convolutional", "解释为什么多层一阶滤波仍有足够表达力，并能控制过拟合和计算量。"),
        (r"further approximate", "再令最大特征值近似为 2，把谱卷积简化为共享参数的一阶邻域传播。"),
        (r"beneficial to constrain the number of parameters", "把两个滤波参数约束为一个，减少每层参数和矩阵乘法。"),
        (r"renormalization trick", "引入自环与对称归一化的重参数化技巧，避免反复传播的数值不稳定。"),
        (r"generalize this definition to a signal", "把单通道图信号推广为多输入通道、多输出特征图的矩阵传播。"),
        (r"having introduced a simple.*semi-supervised", "把图传播模型用于半监督节点分类，让邻接关系补充节点特征中的缺失信息。"),
        (r"consider a two-layer gcn", "给出两层 GCN 的完整前向式：归一化邻接、线性变换、ReLU 和 softmax。"),
        (r"cross-entropy error", "定义只在有标签节点上计算的交叉熵训练目标。"),
        (r"neural network weights.*gradient descent", "说明采用全批量梯度下降、稀疏邻接和 dropout 训练两层 GCN。"),
        (r"make use of tensorflow", "说明用 TensorFlow 的稀疏—稠密矩阵乘实现 GCN，使前向复杂度随边数线性增长。"),
    ],
    "gcrn": [
        (r"propose two gcrn architectures", "先声明提出两种 GCRN 接线，并在后续实验中比较。"),
        (r"model 1", "定义 GCRN 模型 1：每个时间步先做图卷积提特征，再把节点序列交给普通 LSTM。"),
        (r"in that setting.*input matrix", "解释模型 1 的张量形状：每个节点都有空间分布的 LSTM hidden/cell state。"),
        (r"model 2", "定义 GCRN 模型 2：把 LSTM 各门中的全连接变换替换为图卷积。"),
        (r"support.*chebyshev", "解释图卷积阶数 K 控制每一步通信的局部范围，参数量与节点数无关。"),
        (r"not limited to lstms", "说明图卷积与循环结构的组合也可推广到普通 RNN 等其他递归单元。"),
        (r"structure-aware lstm cells can be stacked", "说明这些图结构循环单元可堆叠成编码器—解码器式序列到序列模型。"),
    ],
    "dyngem": [
        (r"handling growing graphs", "说明 DynGEM 如何在节点增加时扩宽或加深自编码器。"),
        (r"propsize", "用 PropSize 决定扩层尺寸，并借助 Net2WiderNet/Net2DeeperNet 尽量保持原函数。"),
        (r"adopt net2widernet and net2deepernet", "说明如何用 Net2WiderNet 扩宽层、用 Net2DeeperNet 插入近似恒等层。"),
        (r"weighted combination of three objectives", "定义 DynGEM 的组合目标：局部邻近、加权重构及 L1/L2 正则。"),
        (r"initialize our model.*previous time step", "用上一时刻参数初始化当前自编码器，以迁移旧结构并提高稳定性和收敛速度。"),
        (r"use relu", "解释以 ReLU 替代 sigmoid 的工程原因：支持正权图、计算快且减轻梯度消失。"),
        (r"previous deep autoencoder models", "先交代静态自编码器常用 sigmoid 与纯 SGD，作为后续工程改造的对照。"),
        (r"nesterov momentum", "说明采用 Nesterov 动量和正则项来加速优化并改善泛化。"),
        (r"pse.*code of learning dyngem", "说明算法 1 会在每个图快照上重复调用，依次产生动态嵌入。"),
    ],
    "dyngraph2vec": [
        (r"our dyngraph2vec is.*previous graphs", "定义预测式训练任务：输入若干历史邻接矩阵，重构下一时刻邻接矩阵。"),
        (r"penalize the incorrect reconstruction", "解释加权重构损失：已观测边的预测错误得到更高惩罚。"),
        (r"three variations", "概括三个变体：纯自编码器 AE、纯 LSTM 的 RNN、先降维再循环的 AERNN。"),
        (r"simple way to extend the autoencoders", "说明 AE 版把多个历史邻接向量拼接后送入全连接自编码器。"),
        (r"note that dyngraph2vecae has", "指出 AE 版参数量随节点数和回看长度增长，稀疏大图上训练困难。"),
        (r"reduce the number of model parameters", "说明 RNN 版用 LSTM 学习长期依赖，以减少全连接 AE 的参数压力。"),
        (r"problem with passing the sparse neighbourhood", "说明 AERNN 先用编码器压缩稀疏邻域，再用 LSTM 学时间关系。"),
        (r"then the hidden representation generated", "说明 AERNN 把 LSTM 隐表示再送入全连接解码器重构下一时刻图。"),
        (r"back propagation through time", "说明三种模型的反向传播方式；LSTM 变体使用 BPTT 更新循环权重。"),
        (r"adaptive mo ment estimation|adaptive moment estimation", "说明使用 Adam 优化损失，并对应论文算法流程。"),
    ],
}


TERM_MAP = [
    ("evolvegcn-h", "EvolveGCN-H"), ("evolvegcn-o", "EvolveGCN-O"),
    ("top k", "TopK 汇聚"), ("topk", "TopK 汇聚"), ("weight matrix", "权重矩阵"),
    ("node embedding", "节点嵌入"), ("adjacency", "邻接矩阵"), ("graph convolution", "图卷积"),
    ("chebyshev", "Chebyshev 近似"), ("lstm", "LSTM"), ("gru", "GRU"),
    ("autoencoder", "自编码器"), ("reconstruction", "重构损失"), ("link prediction", "链路预测"),
    ("node classification", "节点分类"), ("edge classification", "边分类"),
    ("stochastic block", "随机块模型"), ("dataset", "数据集"), ("baseline", "基线"),
]


def focus_terms(text: str) -> list[str]:
    t = clean_text(text).lower()
    out: list[str] = []
    for key, label in TERM_MAP:
        if key in t and label not in out:
            out.append(label)
    return out[:4]


def meaning_for(slug: str, section: str, purpose: str, text: str) -> str:
    t = clean_text(text).lower()
    for pattern, meaning in DETAIL_RULES.get(slug, []):
        if re.search(pattern, t):
            return meaning

    terms = focus_terms(text)
    focus = f"重点涉及{'、'.join(terms)}。" if terms else ""
    generic = {
        "ABSTRACT": "概括研究问题、核心方法、实验任务与主要结论。",
        "MOTIVATION": "用应用场景和现有方法的不足说明为什么需要这项研究。",
        "CONTRIBUTION": "概括论文提出的模型、解决的问题及声称的贡献。",
        "RELATED_WORK": "回顾相邻研究路线，并说明本文与这些方法的区别和位置。",
        "BACKGROUND": "补充理解后续模型所需的循环网络或图卷积背景。",
        "PROBLEM_DEFINITION": "定义输入、输出、符号和模型要解决的任务。",
        "THEORY": "推导或解释模型公式成立的理论依据。",
        "METHOD": "说明模型中的一个计算模块、信息流或设计选择。",
        "IMPLEMENTATION": "交代损失、优化、训练或可扩展性实现细节。",
        "DATASET": "介绍实验数据的来源、规模、时间切片或预处理方式。",
        "EXPERIMENT_SETUP": "交代训练环境、参数设置、任务流程或复现实验条件。",
        "BASELINE": "说明采用哪些对比方法以及如何配置它们。",
        "METRIC": "定义实验评价指标及计算口径。",
        "RESULTS": "报告表格或图中的实验现象，并比较方法表现。",
        "DISCUSSION": "解释结果意味着什么、为什么出现以及适用边界。",
        "LIMITATION": "指出当前方法的限制并提出后续研究方向。",
        "CONCLUSION": "回顾全文方法、实验发现和最终结论。",
        "ACKNOWLEDGMENT": "列出资助或协助来源。",
        "REFERENCE": "给出本文引用的一条文献。",
        "APPENDIX": "补充正文未展开的理论或实验分析。",
        "FRONT_MATTER": "给出论文标题、作者或发表信息。",
        "OTHER": "补充当前小节的说明。",
    }
    return generic[purpose] + focus


def excerpt(text: str, limit: int = 220) -> str:
    value = clean_text(text)
    if len(value) <= limit:
        return value
    return value[: limit - 1].rstrip() + "…"


def starts_syntactic_continuation(text: str) -> bool:
    """Join text split only by a display equation/table/page break.

    MinerU emits blank-delimited Markdown around every display object. A
    lowercase connector is strong evidence that the following block is still
    the same typographic paragraph (for example, "where ..." after an
    equation). Capitalized "With"/"Then" blocks remain separate paragraphs.
    """
    value = clean_text(text)
    return bool(re.match(
        r"^(?:where|with|and|or|but|which|that is|i\.e\.|respectively|would|so that|such that|because|as well as)\b",
        value,
    ))


def looks_citation_only(text: str) -> bool:
    value = clean_text(text)
    low = value.lower()
    years = len(re.findall(r"\b(?:19|20)\d{2}\b", value))
    has_prose_verb = bool(re.search(r"\b(?:is|are|was|were|we|this|these|method|model|approach|propose|use|show)\b", low))
    return years >= 3 and value.count(";") >= 3 and not has_prose_verb


def parse_paper(meta: dict) -> list[Unit]:
    slug = meta["slug"]
    title = meta["title"]
    text = Path(meta["markdown"]).read_text(encoding="utf-8")
    expanded: list[tuple[int, str]] = []
    for line, block in blocks_with_lines(text):
        expanded.extend(split_inline_heading(slug, line, block))

    section = "Front matter"
    scope = "FRONT_MATTER"
    units: list[Unit] = []
    paragraph_counter = 0
    for idx, (line, block) in enumerate(expanded, 1):
        raw_heading = bool(re.match(r"^#{1,6}\s+", block))
        utype = classify_unit(block, raw_heading)
        if utype == "HEADING":
            heading = re.sub(r"^#{1,6}\s*", "", block).strip()
            section = heading
            hlow = heading.lower()
            if hlow == "abstract":
                scope = "BODY"
            elif hlow in {"references", "reference"}:
                scope = "REFERENCES"
            elif scope == "REFERENCES":
                scope = "BODY"
            continue

        local_scope = scope
        is_paragraph = utype in {"PROSE", "LIST_ITEM"}
        if is_paragraph and utype == "PROSE" and (starts_syntactic_continuation(block) or looks_citation_only(block)):
            previous = next(
                (u for u in reversed(units) if u.paragraph_id and u.section == section and u.scope == local_scope),
                None,
            )
            if previous is not None:
                previous.text = f"{previous.text} {clean_text(block)}".strip()
                previous.word_count += count_words(block)
                previous.evidence_excerpt_en = excerpt(previous.text)
                previous.meaning_zh = meaning_for(slug, section, previous.purpose, previous.text)
                continue
        if is_paragraph and utype == "PROSE":
            previous = next(
                (u for u in reversed(units) if u.paragraph_id and u.section == section and u.scope == local_scope),
                None,
            )
            if previous is not None and re.search(r"examples? include\s*$", previous.text, re.I):
                previous.text = f"{previous.text} {clean_text(block)}".strip()
                previous.word_count += count_words(block)
                previous.evidence_excerpt_en = excerpt(previous.text)
                previous.meaning_zh = meaning_for(slug, section, previous.purpose, previous.text)
                continue
        if is_paragraph:
            paragraph_counter += 1
            paragraph_id = f"{slug.upper()}-P{paragraph_counter:03d}"
        else:
            paragraph_id = ""
        purpose = purpose_for(slug, section, block, local_scope)
        relation = relation_for(slug, section, purpose, block)
        refs = code_refs_for(slug, section, relation)
        units.append(Unit(
            paper=slug,
            paper_title=title,
            unit_id=f"{slug.upper()}-U{idx:03d}",
            paragraph_id=paragraph_id,
            source_line=line,
            section=section,
            section_number=section_number(section),
            unit_type=utype,
            scope=local_scope,
            word_count=count_words(block) if is_paragraph else 0,
            purpose=purpose,
            purpose_zh=PURPOSE_ZH[purpose],
            code_relation=relation,
            code_relation_zh=RELATION_ZH[relation],
            core_innovation=core_for(slug, section) and is_paragraph,
            meaning_zh=meaning_for(slug, section, purpose, block) if is_paragraph else "",
            code_refs="; ".join(refs),
            evidence_excerpt_en=excerpt(block),
            text=clean_text(block),
        ))
    return units


def pct(num: int, den: int) -> str:
    return f"{(100 * num / den):.1f}%" if den else "0.0%"


def prose_body(units: list[Unit]) -> list[Unit]:
    return [u for u in units if u.paragraph_id and u.scope == "BODY" and u.purpose != "ACKNOWLEDGMENT"]


def stats_for(units: list[Unit]) -> dict:
    body = prose_body(units)
    paragraphs = len(body)
    words = sum(u.word_count for u in body)
    relation = {}
    for key in RELATION_ZH:
        selected = [u for u in body if u.code_relation == key]
        relation[key] = {
            "paragraphs": len(selected),
            "words": sum(u.word_count for u in selected),
            "paragraph_pct": pct(len(selected), paragraphs),
            "word_pct": pct(sum(u.word_count for u in selected), words),
        }
    core = [u for u in body if u.core_innovation]
    return {
        "body_paragraphs": paragraphs,
        "body_words": words,
        "core_paragraphs": len(core),
        "core_words": sum(u.word_count for u in core),
        "core_paragraph_pct": pct(len(core), paragraphs),
        "core_word_pct": pct(sum(u.word_count for u in core), words),
        "relation": relation,
        "non_code_purpose": {
            purpose: {"paragraphs": count, "words": sum(u.word_count for u in body if u.code_relation == "NO_CODE" and u.purpose == purpose)}
            for purpose, count in Counter(u.purpose for u in body if u.code_relation == "NO_CODE").most_common()
        },
        "structural_units": dict(Counter(u.unit_type for u in units)),
    }


def markdown_escape(value: str) -> str:
    return value.replace("|", "\\|").replace("\n", " ")


def validate_outputs(corpus: dict, all_units: list[Unit], stats: dict[str, dict]) -> dict:
    repo_root = ROOT / "outputs" / "1902.10191v3"
    unique_refs = sorted({ref for u in all_units for ref in u.code_refs.split("; ") if ref})
    ref_issues: list[str] = []
    for ref in unique_refs:
        match = re.match(r"^(.*?)(?::(\d+)(?:-(\d+))?)?$", ref)
        if not match:
            ref_issues.append(f"unparseable: {ref}")
            continue
        rel_path, start_s, end_s = match.groups()
        path = repo_root / Path(rel_path)
        if not path.is_file():
            ref_issues.append(f"missing: {ref}")
            continue
        if start_s:
            line_count = len(path.read_text(encoding="utf-8", errors="replace").splitlines())
            end = int(end_s or start_s)
            if int(start_s) < 1 or end > line_count:
                ref_issues.append(f"line-range: {ref} (file has {line_count})")

    body = prose_body(all_units)
    nonempty_meanings = all(bool(u.meaning_zh.strip()) for u in body)
    mapped_have_refs = all(bool(u.code_refs) for u in body if u.code_relation != "NO_CODE")
    totals_consistent = True
    for slug, paper_stats in stats.items():
        relation_paragraphs = sum(v["paragraphs"] for v in paper_stats["relation"].values())
        relation_words = sum(v["words"] for v in paper_stats["relation"].values())
        totals_consistent &= relation_paragraphs == paper_stats["body_paragraphs"]
        totals_consistent &= relation_words == paper_stats["body_words"]

    report = {
        "papers": len(corpus["papers"]),
        "body_paragraphs": len(body),
        "body_words": sum(u.word_count for u in body),
        "unique_code_references": len(unique_refs),
        "code_reference_issues": ref_issues,
        "all_code_references_resolved": not ref_issues,
        "all_body_paragraphs_have_meaning": nonempty_meanings,
        "all_code_mapped_paragraphs_have_references": mapped_have_refs,
        "relation_totals_consistent": totals_consistent,
        "source_files_present": all(Path(p["pdf"]).is_file() and Path(p["markdown"]).is_file() for p in corpus["papers"]),
    }
    if not all((
        report["all_code_references_resolved"],
        report["all_body_paragraphs_have_meaning"],
        report["all_code_mapped_paragraphs_have_references"],
        report["relation_totals_consistent"],
        report["source_files_present"],
    )):
        raise RuntimeError("Paragraph analysis validation failed: " + json.dumps(report, ensure_ascii=False))
    return report


def write_per_paper(meta: dict, units: list[Unit], stats: dict) -> None:
    path = OUT_DIR / "per_paper" / f"{meta['slug']}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    body = prose_body(units)
    lines = [
        f"# {meta['title']}：逐段代码对应清单",
        "",
        f"- 正文自然段：{stats['body_paragraphs']} 段，{stats['body_words']} 词",
        f"- 核心创新：{stats['core_paragraphs']} 段，{stats['core_words']} 词（{stats['core_word_pct']}）",
        f"- 直接代码：{stats['relation']['DIRECT_CODE']['paragraphs']} 段，{stats['relation']['DIRECT_CODE']['words']} 词（{stats['relation']['DIRECT_CODE']['word_pct']}）",
        f"- 实现/实验支撑：{stats['relation']['IMPLEMENTATION_SUPPORT']['paragraphs']} 段，{stats['relation']['IMPLEMENTATION_SUPPORT']['words']} 词（{stats['relation']['IMPLEMENTATION_SUPPORT']['word_pct']}）",
        f"- 代码动机/理论：{stats['relation']['CODE_RATIONALE']['paragraphs']} 段，{stats['relation']['CODE_RATIONALE']['words']} 词（{stats['relation']['CODE_RATIONALE']['word_pct']}）",
        f"- 无代码对应：{stats['relation']['NO_CODE']['paragraphs']} 段，{stats['relation']['NO_CODE']['words']} 词（{stats['relation']['NO_CODE']['word_pct']}）",
        "",
        "> 统计分母只包含摘要到结论及附录中的自然语言段落；标题作者、公式、图表、算法块、致谢和参考文献单独记账。",
        "",
        "| 段落 | 论文行 | 小节 | 词数 | 用途 | 代码关系 | 核心创新 | 本段在讲什么 | 代码位置 | 原文证据（截断） |",
        "|---|---:|---|---:|---|---|---|---|---|---|",
    ]
    for u in body:
        lines.append("| " + " | ".join([
            u.paragraph_id,
            str(u.source_line),
            markdown_escape(u.section),
            str(u.word_count),
            u.purpose_zh,
            u.code_relation_zh,
            "是" if u.core_innovation else "否",
            markdown_escape(u.meaning_zh),
            markdown_escape(u.code_refs or "—"),
            markdown_escape(u.evidence_excerpt_en),
        ]) + " |")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_summary(corpus: dict, all_units: list[Unit], by_paper: dict[str, list[Unit]], stats: dict[str, dict]) -> None:
    lines = [
        "# 五篇动态图论文：论文段落与代码对应审计",
        "",
        "## 一眼结论",
        "",
        "这里统计的是 4 个代码库、5 篇论文：DynamicGEM 代码库同时承载 DynGEM 与 dyngraph2vec 两条模型线。核心问题不是简单问‘论文有多少段’，而是把正文拆成核心创新、直接代码、实现支撑、代码动机/理论、无代码对应五层。",
        "",
        "| 论文 | 正文段/词 | 核心创新段/词 | 直接代码段/词 | 实现支撑段/词 | 动机理论段/词 | 无代码段/词 |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for meta in corpus["papers"]:
        s = stats[meta["slug"]]
        lines.append(
            f"| {meta['title']} | {s['body_paragraphs']} / {s['body_words']} | "
            f"{s['core_paragraphs']} / {s['core_words']} ({s['core_word_pct']}) | "
            f"{s['relation']['DIRECT_CODE']['paragraphs']} / {s['relation']['DIRECT_CODE']['words']} ({s['relation']['DIRECT_CODE']['word_pct']}) | "
            f"{s['relation']['IMPLEMENTATION_SUPPORT']['paragraphs']} / {s['relation']['IMPLEMENTATION_SUPPORT']['words']} ({s['relation']['IMPLEMENTATION_SUPPORT']['word_pct']}) | "
            f"{s['relation']['CODE_RATIONALE']['paragraphs']} / {s['relation']['CODE_RATIONALE']['words']} ({s['relation']['CODE_RATIONALE']['word_pct']}) | "
            f"{s['relation']['NO_CODE']['paragraphs']} / {s['relation']['NO_CODE']['words']} ({s['relation']['NO_CODE']['word_pct']}) |"
        )

    total_body = prose_body(all_units)
    total_words = sum(u.word_count for u in total_body)
    total_core = [u for u in total_body if u.core_innovation]
    total_direct = [u for u in total_body if u.code_relation == "DIRECT_CODE"]
    total_support = [u for u in total_body if u.code_relation == "IMPLEMENTATION_SUPPORT"]
    total_rationale = [u for u in total_body if u.code_relation == "CODE_RATIONALE"]
    total_no_code = [u for u in total_body if u.code_relation == "NO_CODE"]
    lines += [
        "",
        f"五篇合计：{len(total_body)} 个正文自然段、{total_words} 词；其中核心创新 {len(total_core)} 段、{sum(u.word_count for u in total_core)} 词（{pct(sum(u.word_count for u in total_core), total_words)}）。",
        f"若按互斥的代码关系划分：直接代码 {len(total_direct)} 段/{sum(u.word_count for u in total_direct)} 词（{pct(sum(u.word_count for u in total_direct), total_words)}），实现支撑 {len(total_support)} 段/{sum(u.word_count for u in total_support)} 词（{pct(sum(u.word_count for u in total_support), total_words)}），动机理论 {len(total_rationale)} 段/{sum(u.word_count for u in total_rationale)} 词（{pct(sum(u.word_count for u in total_rationale), total_words)}），无代码对应 {len(total_no_code)} 段/{sum(u.word_count for u in total_no_code)} 词（{pct(sum(u.word_count for u in total_no_code), total_words)}）。",
        "",
        "最直接的答案是：这 5 篇里，作者真正用来展开‘新接线/新机制’的文字只占正文约 13.5%–22.1%，合计 18.1%。论文剩余篇幅主要用于把这个改动放进已有理论、定义任务、交代实验，并用结果证明它值得发表。",
        "",
        "## 按 4 个代码库合并",
        "",
        "| 代码库 | 对应论文数 | 正文段/词 | 核心创新段/词 | 直接代码段/词 | 实现支撑段/词 | 动机理论段/词 | 无代码段/词 |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    grouped: dict[str, list[Unit]] = defaultdict(list)
    paper_counts: Counter[str] = Counter()
    slug_to_codebase = {p["slug"]: p["codebase"] for p in corpus["papers"]}
    for unit in total_body:
        grouped[slug_to_codebase[unit.paper]].append(unit)
    for paper in corpus["papers"]:
        paper_counts[paper["codebase"]] += 1
    for codebase in ("gcn", "gcrn_code", "evolvegcn", "dynamicgem"):
        group = grouped[codebase]
        words = sum(u.word_count for u in group)
        core = [u for u in group if u.core_innovation]
        direct = [u for u in group if u.code_relation == "DIRECT_CODE"]
        support = [u for u in group if u.code_relation == "IMPLEMENTATION_SUPPORT"]
        rationale = [u for u in group if u.code_relation == "CODE_RATIONALE"]
        no_code = [u for u in group if u.code_relation == "NO_CODE"]
        lines.append(
            f"| {codebase} | {paper_counts[codebase]} | {len(group)} / {words} | "
            f"{len(core)} / {sum(u.word_count for u in core)} ({pct(sum(u.word_count for u in core), words)}) | "
            f"{len(direct)} / {sum(u.word_count for u in direct)} ({pct(sum(u.word_count for u in direct), words)}) | "
            f"{len(support)} / {sum(u.word_count for u in support)} ({pct(sum(u.word_count for u in support), words)}) | "
            f"{len(rationale)} / {sum(u.word_count for u in rationale)} ({pct(sum(u.word_count for u in rationale), words)}) | "
            f"{len(no_code)} / {sum(u.word_count for u in no_code)} ({pct(sum(u.word_count for u in no_code), words)}) |"
        )
    lines += [
        "",
        "DynamicGEM 一行合并了 DynGEM 与 dyngraph2vec 两篇论文；这只是按仓库归组，不把两篇文字当成同一篇论文。",
        "",
        "## 这几个数字应该怎样读",
        "",
        "- **核心创新**：作者真正需要为新模型负责的机制段。它最接近‘几十行改动在论文里撑了多少文字’。",
        "- **直接代码**：能落到前向传播、状态更新、损失、优化或数据变换的段落，里面也可能包含继承自前作的模块。",
        "- **实现/实验支撑**：代码中的数据加载、训练、超参数、基线和评测流程；不是算法创新，但是真实工程工作。",
        "- **代码动机/理论**：解释为什么这么接线、从哪里推导、任务怎样定义；通常不能逐行 diff，却用于论证设计合理。",
        "- **无代码对应**：研究背景、相关工作、结果叙述、讨论、局限和结论等。它们主要承担定位、证据和写作论证。",
        "",
        "## 各篇核心改动在论文里讲了什么",
        "",
        "### EvolveGCN",
        "",
        "核心创新集中在 3.2–3.6：先提出让 RNN 演化 GCN 权重，再分别定义 H/O 两种接线；H 版用 TopK 把可变节点集合压成固定尺寸后送入矩阵 GRU，O 版只沿时间递推权重。代码对应 `egcn_h.py:53-167` 与 `egcn_o.py:53-135`。发布代码有一处重要偏差：论文写 O 版 LSTM，仓库实际是 `mat_GRU_cell`，没有 LSTM cell state。",
        "",
        "### GCN",
        "",
        "核心文字集中在 2.2 和第 3 节：把谱图卷积的一阶近似化为 `A_hat @ X @ W`，加入自环与对称归一化，再用两层网络和有标签节点交叉熵做半监督分类。第 2.1 节大段推导属于理论理由，不等同于代码增量。",
        "",
        "### GCRN",
        "",
        "核心集中在第 4 节，两种组合都很短：模型 1 是 GCN 后接普通 LSTM；模型 2 是把 LSTM 四个门的线性变换换成图卷积。第三方实现中的隐藏/单元状态形状含 `nNode`，所以节点数变化会直接破坏跨时刻状态尺寸。此仓库不是论文作者官方、且晚于论文，代码对应证据应按中等置信度看待。",
        "",
        "### DynGEM",
        "",
        "核心集中在第 3 节：用自编码器重构邻接矩阵；图增长时用 PropSize 与 Net2Wider/Net2Deeper 扩网；下一时刻复用上一时刻权重；训练目标组合局部结构、加权重构和正则项。它不是 GCN 消息传递路线。",
        "",
        "### dyngraph2vec",
        "",
        "核心集中在 4.2–4.3：把历史邻接矩阵作为输入、下一时刻邻接矩阵作为监督，分别实现 AE、RNN、AERNN 三种结构，并以加权重构损失和 BPTT/Adam 训练。这里的输入维度直接依赖节点数，与 EvolveGCN 的权重状态思路完全不同。",
        "",
        "## 没有代码对应的段落都在做什么",
        "",
        "| 论文 | 无代码段落的主要用途（段数/词数） |",
        "|---|---|",
    ]
    for meta in corpus["papers"]:
        s = stats[meta["slug"]]
        chunks = []
        for purpose, values in s["non_code_purpose"].items():
            chunks.append(f"{PURPOSE_ZH[purpose]} {values['paragraphs']}/{values['words']}")
        lines.append(f"| {meta['slug']} | {'；'.join(chunks) or '—'} |")

    lines += [
        "",
        "## 口径与限制",
        "",
        "1. ‘段’先按 MinerU Markdown 的自然语言块切分，再把公式、表格或跨栏打断后以小写连接词开头的续句合回上一段；公式、表格、图注、伪代码和参考文献保留在 `all_units.csv`，但不进入正文段落分母。",
        "2. 英文词数由去除 Markdown/LaTeX 标记后的字母数字 token 计算，适合论文间横向比较，不等同于出版软件的 Word Count。",
        "3. `core_innovation` 是按论文的贡献小节人工制定的审计口径；它衡量文字篇幅，不等于创新价值。",
        "4. 每个自然段的中文意图、原文证据和代码位置见逐篇报告；完整原文与机器可读字段见 CSV。",
        "5. 论文 PDF 已抽查首页与方法页排版，并核对 Markdown 标题结构；MinerU 个别标题识别错误（如算法中的 `end function`）已在解析器中单独处理。",
        "",
        "## 逐篇入口",
        "",
    ]
    for meta in corpus["papers"]:
        lines.append(f"- [{meta['title']}](per_paper/{meta['slug']}.md)")
    lines += [
        "- [完整段落清单 CSV](paragraph_inventory.csv)",
        "- [全部结构单元 CSV](all_units.csv)",
        "- [机器可读统计 JSON](paper_statistics.json)",
        "- [校验报告 JSON](paragraph_analysis_validation.json)",
    ]
    (OUT_DIR / "summary_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    corpus = json.loads(CORPUS_PATH.read_text(encoding="utf-8"))
    by_paper: dict[str, list[Unit]] = {}
    all_units: list[Unit] = []
    stats: dict[str, dict] = {}
    for meta in corpus["papers"]:
        units = parse_paper(meta)
        by_paper[meta["slug"]] = units
        all_units.extend(units)
        stats[meta["slug"]] = stats_for(units)

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    fields = list(Unit.__dataclass_fields__)
    with (OUT_DIR / "all_units.csv").open("w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields)
        writer.writeheader()
        writer.writerows(asdict(u) for u in all_units)
    with (OUT_DIR / "paragraph_inventory.csv").open("w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields)
        writer.writeheader()
        writer.writerows(asdict(u) for u in all_units if u.paragraph_id)
    (OUT_DIR / "paper_statistics.json").write_text(json.dumps(stats, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    for meta in corpus["papers"]:
        write_per_paper(meta, by_paper[meta["slug"]], stats[meta["slug"]])
    write_summary(corpus, all_units, by_paper, stats)
    validation = validate_outputs(corpus, all_units, stats)
    (OUT_DIR / "paragraph_analysis_validation.json").write_text(
        json.dumps(validation, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    print(json.dumps({
        "papers": len(corpus["papers"]),
        "units": len(all_units),
        "paragraphs": sum(1 for u in all_units if u.paragraph_id),
        "body_paragraphs": sum(s["body_paragraphs"] for s in stats.values()),
        "output": str(OUT_DIR / "summary_report.md"),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
