# EvolveGCN 代码级技术增量报告

## 一句话结论

EvolveGCN 的实际增量不是简单地“在 GCN 后面再接一个 RNN”，而是把时间递归的对象从“每个节点的 embedding / hidden state”换成“每层 GCN 的权重矩阵”。因此，跨时间保存的状态尺寸从依赖节点数的 `N × d` 变为只依赖特征维度的 `F_in × F_out`，这才是它能处理节点出现、消失和变化的代码基础。

## 本次锁定的代码版本

| 对象 | 谱系角色 | 锁定 commit | commit 时间 | 质量判断 |
|---|---|---|---|---|
| IBM/EvolveGCN | TARGET | `8ab846906fb35c48d0d4c48bcb70ad6ed508e2f6` | 2019-11-18 | 官方论文代码 release |
| tkipf/gcn | USES | `78ad09243b408dfb10480e23be3971be31b228d1` | 2016-12-03 | 官方 GCN 实现 |
| Zhangyang823/gconvRNN | THIRD_PARTY_GCRN_REIMPLEMENTATION | `799bfb539778b724736dceabcf1e3621aa1cfee1` | 2020-01-09 | 有完整代码，但晚于论文且不是官方仓库，仅作辅助证据 |
| palash1992/DynamicGEM | COMPARES_WITH | `66a296b2c73cdbba503cee54d260bdc1e5d0559c` | 2019-05-09 | 作者官方仓库；同时覆盖 DynGEM 与 dyngraph2vec |

GCRN 的 Exa 第一候选在论文时间附近只有 README；论文合作者的仓库主要是 LaTeX 论文源，没有模型实现。因此，本报告对 GCRN 的主判断优先采用 EvolveGCN 自带的 `GCN-GRU` baseline，第三方 `gconvRNN` 只用来验证“节点级循环状态”的代码形态。

## 方法结构对照

| 维度 | 静态 GCN | GCRN / GCN-GRU | DynGEM / dyngraph2vec | EvolveGCN |
|---|---|---|---|---|
| 时间状态 | 无 | 节点 embedding 或每节点 LSTM/GRU 状态 | 节点 embedding、历史邻接行、上一时刻自编码器 | GCN 权重矩阵 |
| 状态尺寸 | - | `N × d` | 输入/输出常含 `N` | `F_in × F_out` |
| 图卷积参数 | 训练后固定 | 固定卷积器产生 embedding，再让 RNN 处理；或把图卷积放进门控 | 不以 GCN message passing 为核心 | 每个时间步先更新权重，再做 GCN |
| 主要目标 | 节点分类 | 序列/节点表示建模 | 加权邻接重构与 embedding 预测 | link / edge / node 分类的端到端交叉熵 |
| 节点集合变化 | 单图场景 | 节点状态需要对齐 | 通过扩展自编码器或固定 `node_num` 处理 | 递归状态本身不含节点维度 |

## 代码证据 1：从固定 GCN 权重到“权重随时间演化”

原始 GCN 在 `gcn/gcn/layers.py` 的 `GraphConvolution` 中创建固定的 `weights_i`（第 132-156 行），前向计算是 `support @ (X @ W)`（第 163-181 行）。`gcn/gcn/models.py` 第 135-176 行只是把两个这种固定层叠起来。

EvolveGCN-H 在 `egcn_h.py` 第 53-57 行把 `GCN_init_weights` 交给 `mat_GRU_cell`；第 64-71 行对每个时间步执行：

1. `GCN_weights = evolve_weights(previous_weights, current_node_embeddings, mask)`；
2. `node_embs = activation(Ahat @ (node_embs @ GCN_weights))`。

第二步仍保留 GCN 的核心乘法结构，真正新增的是第一步：每个时间步使用不同的、由循环单元生成的 GCN 权重。这比“把 GCN 输出喂给 RNN”更准确地描述了代码增量。

## 代码证据 2：与 GCN-GRU / GCRN 的关键差别

EvolveGCN 自带 baseline `models.py` 第 79-102 行先为每个时间步算 GCN embedding，将结果 `torch.stack` 成序列，再送进 LSTM；`Sp_GCN_GRU_A` 在第 105-111 行仅把 LSTM 换成 GRU。这就是论文所说与 GCRN Method 1 概念相同的 GCN-GRU 路线。

第三方 GCRN 实现也呈现相同的节点级依赖：`model.py` 第 115-120 行的 LSTM cell state 是 `[batch_size, nNode, num_units]`；第 192-216 行分别对当前输入和上一步隐藏状态做 Chebyshev 图卷积，再更新每个节点的 `c` 和 `h`。

EvolveGCN-H 的循环 hidden state 则是 `GCN_weights`，形状由 `in_feats × out_feats` 决定。节点数只在当前时间步的 `Ahat` 与 `node_embs` 中出现，不进入跨时间保存的权重状态。这是它与 GCN-GRU/GCRN 最本质的代码差异。

## 代码证据 3：H 版如何把可变节点集合压成固定尺寸

`egcn_h.py` 第 96-106 行需要把当前节点 embedding 输入矩阵 GRU。由于节点数 `N` 可变，而权重矩阵列数固定，`TopK` 在第 136-167 行完成尺寸对齐：

- 用可学习 `scorer` 给每个节点打分；
- 叠加 mask，排除当前时间步不存在的节点；
- 选择固定数量 `k = out_feats` 的节点；
- 用 `tanh(score)` 加权后转置为固定宽度矩阵。

这段 `TopK` 不是普通的 pooling 装饰，而是 EvolveGCN-H 能把可变 `N × F` 节点集合接到固定 `F_in × F_out` 权重状态上的关键适配层。

## 代码证据 4：O 版完全绕开节点 embedding

`egcn_o.py` 第 64-71 行更新权重时只传入上一时刻 `GCN_weights`，不传节点 embedding；第 96-104 行直接令 `z_topk = prev_Q`。因此 O 版的权重演化只依赖过去的权重状态，当前节点特征只在随后执行图卷积时参与计算。

这也解释了论文中“H 版适合节点特征有信息，O 版更偏向图结构变化”的说法在代码里的真实落点：区别不是换了数据集，而是循环单元有没有看到节点 embedding。

## 论文描述与 release 代码的一个重要不一致

论文 Markdown 的第 3.2 节把 EvolveGCN-O 描述为 LSTM，并强调 cell context；但 `egcn_o.py` 第 53 行实际实例化的是 `mat_GRU_cell`，第 99-106 行使用 update/reset/candidate 三组 GRU 门，没有独立 LSTM cell state。换句话说：

- 论文抽象：O 版是矩阵 LSTM；
- 2019-11-18 官方 release：O 版是“以旧权重同时作为输入和 hidden state”的矩阵 GRU 变体。

这正是只读论文很容易错过、读代码才能确认的实现事实。`egcn_o.py` 中虽然仍保留 `TopK` 类，但实际 O 版前向路径没有调用它。

## 代码证据 5：与 DynGEM / dyngraph2vec 不是同一条实现路线

DynamicGEM 中的 DynGEM 路线在 `dynamicgem/embedding/sdne_dynamic.py` 第 95 行开始：它把邻接矩阵作为自编码器输入；第 116-204 行加载上一时刻模型，并在节点数增加时通过 `widernet` / `deepernet` 扩大网络；第 227-245 行优化邻接重构误差与相邻节点 embedding 差异。

dyngraph2vecAE 在 `dynamicgem/embedding/dynAE.py` 第 78-131 行同样把输入维度直接设为 `node_num`，用加权 MSE 重构邻接行。`dnn_utils.py` 的循环版本则把 `look_back × n_nodes` 的历史邻接序列送入 LSTM。

EvolveGCN 没有重构邻接矩阵。它通过 GCN 产生当前节点表示，再由 `Classifier` 输出任务 logits；`trainer.py` 第 99-111 行调用 `Cross_Entropy`，后者在 `Cross_Entropy.py` 第 40-49 行计算分类损失。因此 DynamicGEM 更适合标为 `COMPARES_WITH`，而不是 EvolveGCN 的直接代码祖先。

## 最终谱系判断

1. **GCN：保留为 `USES`。** EvolveGCN 直接保留了 GCN 的归一化邻接传播和线性权重结构，只把权重从静态参数变成时间状态。
2. **GCRN / GCN-GRU：保留为关键概念前置。** 它提供了“GCN + RNN”的最直接参照，EvolveGCN 的创新恰好是改变 RNN 所作用的对象。
3. **DynGEM 与 dyngraph2vec：保留为 `COMPARES_WITH`，不递归。** 它们是重要 benchmark，但代码目标、状态表示和训练损失都走另一条路线。
4. **ChebNet：不单独进入 3-4 个主仓库。** 它是 GCRN 的卷积组件，不是 EvolveGCN 官方实现所采用的核心卷积版本；把它加入会重复放大支线。

## 可信度与边界

- EvolveGCN、GCN、DynamicGEM 的结论来自论文时间附近的官方仓库，可信度高。
- GCRN 官方可检索仓库缺少模型代码；第三方实现晚于论文，仅作为辅助。关于 GCRN 的主对比证据来自 EvolveGCN 官方仓库内置的 GCN-GRU baseline 和论文方法定义。
- 这是跨仓库语义比较，不是文本 `git diff`。框架分别涉及 TensorFlow 1、Keras 和 PyTorch，文件名与类名不能直接一一对应。
