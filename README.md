# EvolveGCN 论文谱系、代码增量与文本对应审计

这个项目把“读论文”拆成两步可验证的审计：先沿论文谱系定位真正的代码增量，再统计这些代码机制在论文中占用了多少段落和文字。

当前公开版本包含两个递进 PDF：

- [版本 1：阶段一 - 从论文谱系到代码增量](paper/evolvegcn-code-audit-v1.pdf)
- [版本 2：阶段一完整内容 + 阶段二逐段文本对应](paper/evolvegcn-code-audit-v2.pdf)
- `paper/main.pdf` 与版本 2 内容相同，是默认最新版。

## 核心结论

EvolveGCN 相对 GCN-GRU/GCRN 的关键变化，不是简单增加 RNN，而是把跨时间递归的对象从节点状态 `N × d` 改为 GCN 权重 `F_in × F_out`。这使跨时间状态不再直接依赖节点数量。

对 4 个代码库、5 篇论文的逐段审计显示：274 个正文自然段、23,151 个英文词中，核心创新段为 52 段、4,197 词，占 18.1%。其余文字主要承担理论动机、实验支撑、相关工作、结果讨论和局限说明。

## 两个阶段

### 阶段一：代码增量

1. MinerU 将目标论文解析为结构化 Markdown。
2. Exa 辅助核验论文、引用关系与官方代码仓库。
3. 仓库按论文时间锁定历史 commit，并生成 repo map。
4. 跨 TensorFlow、Keras 和 PyTorch 做语义级代码对照。

主要结果见：

- [`results/stage1/technical_increment_report.md`](results/stage1/technical_increment_report.md)
- [`results/stage1/selected_repos.json`](results/stage1/selected_repos.json)
- [`results/stage1/repo_maps/`](results/stage1/repo_maps/)

### 阶段二：论文文本对应

在阶段一基础上，把五篇论文的正文段落分为：核心创新、直接代码、实现/实验支撑、代码动机/理论、无代码对应。

公开仓库只保存分类、段意和代码位置，不重新发布论文全文或完整转写：

- [`results/stage2/summary_report.md`](results/stage2/summary_report.md)
- [`results/stage2/paragraph_inventory_public.csv`](results/stage2/paragraph_inventory_public.csv)
- [`results/stage2/paper_statistics.json`](results/stage2/paper_statistics.json)
- [`results/stage2/paragraph_analysis_validation.json`](results/stage2/paragraph_analysis_validation.json)

## 复现

Python 3.11+。安装 `requests` 后，在你有合法访问权限的论文 PDF 上运行：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install requests
```

MinerU Token 和 Exa API Key 不进入 Git。可分别写入被 `.gitignore` 排除的 `转mdapikey.md` 与 `exaapi.md` 第一行，然后执行：

```powershell
python .\code\paper_lineage_pipeline.py .\path\to\paper.pdf
python .\code\repo_lineage.py .\outputs\paper-id\selected_repos.json
```

本项目的五篇论文清单在 [`code/paper_corpus.json`](code/paper_corpus.json)。准备语料和重新生成逐段审计时，脚本默认按当前项目约定读取本地输出目录：

```powershell
python .\code\prepare_paper_corpus.py
python .\code\analyze_paper_paragraphs.py
```

## 构建 PDF

安装 Typst 后运行：

```powershell
.\scripts\build-local.ps1 -RenderAll
```

该命令会生成版本 1、版本 2 和默认的 `paper/main.pdf`，并渲染页面供视觉检查。

## 边界

- GCRN 使用的是晚于论文的第三方实现，只作为中等置信度辅助证据。
- EvolveGCN-O 论文描述为矩阵 LSTM，但官方 release 实际实现为矩阵 GRU 变体。
- `core_innovation` 衡量文字篇幅，不直接等价于创新价值。
- 本项目不包含论文 PDF、论文全文转写、API Key、私用启动 ZIP 或克隆的第三方完整仓库。

## 许可与来源

本仓库中的原创报告和整理材料按 [CC BY 4.0](LICENSE) 发布。所分析论文与第三方代码仍归各自作者及其许可证约束；本仓库只提供引用、统计与代码位置，不重新授权第三方内容。

