# evolvegcn repo map

- Role: TARGET
- Paper: EvolveGCN: Evolving Graph Convolutional Networks for Dynamic Graphs
- Repository: https://github.com/IBM/EvolveGCN.git
- Locked commit: `8ab846906fb35c48d0d4c48bcb70ad6ed508e2f6`
- Commit date: 2019-11-18T11:40:06-05:00
- Requested cutoff: 2019-11-19T00:00:00Z
- Code/config files: 39

## File tree

```text
auto_syst_dl.py
bitcoin_dl.py
Cross_Entropy.py
edge_cls_tasker.py
egcn_h.py
egcn_o.py
elliptic_temporal_dl.py
experiments/parameters_auto_syst_egcn_h.yaml
experiments/parameters_auto_syst_egcn_o.yaml
experiments/parameters_bitcoin_alpha_edgecls_egcn_h.yaml
experiments/parameters_bitcoin_alpha_edgecls_egcn_o.yaml
experiments/parameters_bitcoin_alpha_linkpred_egcn_h.yaml
experiments/parameters_bitcoin_alpha_linkpred_egcn_o.yaml
experiments/parameters_bitcoin_otc_edgecls_egcn_h.yaml
experiments/parameters_bitcoin_otc_edgecls_egcn_o.yaml
experiments/parameters_bitcoin_otc_linkpred_egcn_h.yaml
experiments/parameters_bitcoin_otc_linkpred_egcn_o.yaml
experiments/parameters_elliptic_egcn_h.yaml
experiments/parameters_elliptic_egcn_o.yaml
experiments/parameters_example.yaml
experiments/parameters_reddit_egcn_h.yaml
experiments/parameters_reddit_egcn_o.yaml
experiments/parameters_sbm_egcn_h.yaml
experiments/parameters_sbm_egcn_o.yaml
experiments/parameters_uc_irv_mess_egcn_h.yaml
experiments/parameters_uc_irv_mess_egcn_o.yaml
link_pred_tasker.py
log_analyzer.py
logger.py
models.py
node_cls_tasker.py
reddit_dl.py
run_exp.py
sbm_dl.py
splitter.py
taskers_utils.py
trainer.py
uc_irv_mess_dl.py
utils.py
```

## Python symbols

### auto_syst_dl.py

- Imports: datetime, os, tarfile, torch, utils

```text
L11 class Autonomous_Systems_Dataset()
L12 def __init__(self, args)
L20 def load_edges(self, args, tar_archive)
L72 def times_from_names(self, files)
```

### bitcoin_dl.py

- Imports: os, torch, utils

```text
L5 class bitcoin_dataset()
L6 def __init__(self, args)
L91 def cluster_negs_and_positives(self, ratings)
L98 def prepare_node_feats(self, node_feats)
L102 def edges_to_sp_dict(self, edges)
L111 def get_num_nodes(self, edges)
L116 def load_edges(self, bitcoin_args)
L124 def make_contigous_node_ids(self, edges)
```

### Cross_Entropy.py

- Imports: torch, utils

```text
L4 class Cross_Entropy(torch.nn.Module)
L6 def __init__(self, args, dataset)
L13 def dyn_scale(self, task, dataset, weights)
L29 def scale(labels)
L34 def logsumexp(self, logits)
L40 def forward(self, logits, labels)
```

### edge_cls_tasker.py

- Imports: taskers_utils, torch, utils

```text
L6 class Edge_Cls_Tasker()
L7 def __init__(self, args, dataset)
L22 def build_prepare_node_feats(self, args, dataset)
L24 def prepare_node_feats(node_feats)
L34 def build_get_node_feats(self, args, dataset)
L38 def get_node_feats(adj)
L46 def get_node_feats(adj)
L51 def get_node_feats(adj)
L57 def get_sample(self, idx, test)
```

### egcn_h.py

- Imports: math, torch, torch.nn, torch.nn.parameter, utils

```text
L8 class EGCN(torch.nn.Module)
L9 def __init__(self, args, activation, device='cpu', skipfeats=False)
L30 def parameters(self)
L33 def forward(self, A_list, Nodes_list, nodes_mask_list)
L45 class GRCU(torch.nn.Module)
L46 def __init__(self, args)
L59 def reset_param(self, t)
L64 def forward(self, A_list, node_embs_list, mask_list)
L77 class mat_GRU_cell(torch.nn.Module)
L78 def __init__(self, args)
L96 def forward(self, prev_Q, prev_Z, mask)
L111 class mat_GRU_gate(torch.nn.Module)
L112 def __init__(self, rows, cols, activation)
L124 def reset_param(self, t)
L129 def forward(self, x, hidden)
L136 class TopK(torch.nn.Module)
L137 def __init__(self, feats, k)
L144 def reset_param(self, t)
L149 def forward(self, node_embs, mask)
```

### egcn_o.py

- Imports: math, torch, torch.nn, torch.nn.parameter, utils

```text
L8 class EGCN(torch.nn.Module)
L9 def __init__(self, args, activation, device='cpu', skipfeats=False)
L30 def parameters(self)
L33 def forward(self, A_list, Nodes_list, nodes_mask_list)
L45 class GRCU(torch.nn.Module)
L46 def __init__(self, args)
L59 def reset_param(self, t)
L64 def forward(self, A_list, node_embs_list)
L77 class mat_GRU_cell(torch.nn.Module)
L78 def __init__(self, args)
L96 def forward(self, prev_Q)
L112 class mat_GRU_gate(torch.nn.Module)
L113 def __init__(self, rows, cols, activation)
L125 def reset_param(self, t)
L130 def forward(self, x, hidden)
L137 class TopK(torch.nn.Module)
L138 def __init__(self, feats, k)
L145 def reset_param(self, t)
L150 def forward(self, node_embs, mask)
```

### elliptic_temporal_dl.py

- Imports: itertools, numpy, os, tarfile, time, torch, utils

```text
L11 class Elliptic_Temporal_Dataset()
L12 def __init__(self, args)
L24 def load_node_feats(self, elliptic_args, tar_archive)
L37 def load_node_labels(self, elliptic_args, tar_archive)
L57 def load_transactions(self, elliptic_args, tar_archive)
```

### link_pred_tasker.py

- Imports: taskers_utils, torch, utils

```text
L6 class Link_Pred_Tasker()
L28 def __init__(self, args, dataset)
L76 def build_prepare_node_feats(self, args, dataset)
L78 def prepare_node_feats(node_feats)
L88 def build_get_node_feats(self, args, dataset)
L92 def get_node_feats(adj)
L100 def get_node_feats(adj)
L105 def get_node_feats(adj)
L111 def get_sample(self, idx, test, **kwargs)
```

### log_analyzer.py

- Imports: matplotlib.pyplot, numpy, os, pprint, pylab

### logger.py

- Imports: datetime, logging, matplotlib.pyplot, numpy, pprint, scipy.sparse, sklearn.metrics, sys, time, torch, utils

```text
L16 class Logger()
L17 def __init__(self, args, num_classes, minibatch_log_interval=10)
L43 def get_log_file_name(self)
L46 def log_epoch_start(self, epoch, num_minibatches, set, minibatch_log_interval=None)
L94 def log_minibatch(self, predictions, true_classes, loss, **kwargs)
L151 def log_epoch_done(self)
L206 def get_MRR(self, predictions, true_classes, adj, do_softmax=False)
L228 def get_row_MRR(self, probs, true_classes)
L243 def get_MAP(self, predictions, true_classes, do_softmax=False)
L254 def eval_predicitions(self, predictions, true_classes, num_classes)
L280 def eval_predicitions_at_k(self, predictions, true_classes, num_classes, k)
L311 def calc_microavg_eval_measures(self, tp, fn, fp)
L324 def calc_eval_measures_per_class(self, tp, fn, fp, class_id)
L346 def calc_epoch_metric(self, batch_sizes, metric_val)
```

### models.py

- Imports: argparse, math, torch, torch.nn, torch.nn.parameter, utils

```text
L9 class Sp_GCN(torch.nn.Module)
L10 def __init__(self, args, activation)
L26 def forward(self, A_list, Nodes_list, nodes_mask_list)
L44 class Sp_Skip_GCN(Sp_GCN)
L45 def __init__(self, args, activation)
L49 def forward(self, A_list, Nodes_list=None)
L66 class Sp_Skip_NodeFeats_GCN(Sp_GCN)
L67 def __init__(self, args, activation)
L70 def forward(self, A_list, Nodes_list=None)
L79 class Sp_GCN_LSTM_A(Sp_GCN)
L80 def __init__(self, args, activation)
L88 def forward(self, A_list, Nodes_list=None, nodes_mask_list=None)
L105 class Sp_GCN_GRU_A(Sp_GCN_LSTM_A)
L106 def __init__(self, args, activation)
L114 class Sp_GCN_LSTM_B(Sp_GCN)
L115 def __init__(self, args, activation)
L132 def forward(self, A_list, Nodes_list=None, nodes_mask_list=None)
L157 class Sp_GCN_GRU_B(Sp_GCN_LSTM_B)
L158 def __init__(self, args, activation)
L172 class Classifier(torch.nn.Module)
L173 def __init__(self, args, out_features=2, in_features=None)
L192 def forward(self, x)
```

### node_cls_tasker.py

- Imports: taskers_utils, torch, utils

```text
L5 class Node_Cls_Tasker()
L6 def __init__(self, args, dataset)
L26 def build_get_node_feats(self, args, dataset)
L30 def get_node_feats(i, adj)
L38 def get_node_feats(i, adj)
L43 def get_node_feats(i, adj)
L48 def build_prepare_node_feats(self, args, dataset)
L50 def prepare_node_feats(node_feats)
L57 def prepare_node_feats(node_feats)
L62 def get_sample(self, idx, test)
L93 def get_node_labels(self, idx)
L123 class Static_Node_Cls_Tasker(Node_Cls_Tasker)
L124 def __init__(self, args, dataset)
L154 def get_sample(self, idx, test)
```

### reddit_dl.py

- Imports: datetime, os, torch, utils

```text
L6 class Reddit_Dataset()
L7 def __init__(self, args)
L123 def prepare_node_feats(self, node_feats)
L128 def load_edges_from_file(self, edges_file, folder, ids_str_to_int)
```

### run_exp.py

- Imports: Cross_Entropy, auto_syst_dl, bitcoin_dl, edge_cls_tasker, egcn_h, egcn_o, elliptic_temporal_dl, link_pred_tasker, logger, models, node_cls_tasker, numpy, random, reddit_dl, sbm_dl, splitter, time, torch, torch.distributed, trainer, uc_irv_mess_dl, utils

```text
L36 def random_param_value(param, param_min, param_max, type='int')
L48 def build_random_hyper_params(args)
L88 def build_dataset(args)
L120 def build_tasker(args, dataset)
L133 def build_gcn(args, tasker)
L163 def build_classifier(args, tasker)
```

### sbm_dl.py

- Imports: os, torch, utils

```text
L5 class sbm_dataset()
L6 def __init__(self, args)
L35 def cluster_negs_and_positives(self, ratings)
L42 def prepare_node_feats(self, node_feats)
L46 def edges_to_sp_dict(self, edges)
L55 def get_num_nodes(self, edges)
L60 def load_edges(self, sbm_args, starting_line=1)
L68 def make_contigous_node_ids(self, edges)
```

### splitter.py

- Imports: numpy, torch, torch.utils.data, utils

```text
L6 class splitter()
L13 def __init__(self, args, tasker)
L95 class data_split(Dataset)
L96 def __init__(self, tasker, start, end, test, **kwargs)
L106 def __len__(self)
L109 def __getitem__(self, idx)
L115 class static_data_split(Dataset)
L116 def __init__(self, tasker, indexes, test)
L125 def __len__(self)
L128 def __getitem__(self, idx)
```

### taskers_utils.py

- Imports: numpy, time, torch, utils

```text
L34 def get_1_hot_deg_feats(adj, max_deg, num_nodes)
L51 def get_max_degs(args, dataset, all_window=False)
L78 def get_max_degs_static(num_nodes, adj_matrix)
L86 def get_degree_vects(adj, num_nodes)
L92 def get_sp_adj(edges, time, weighted, time_window)
L109 def get_edge_labels(edges, time)
L118 def get_node_mask(cur_adj, num_nodes)
L126 def get_static_sp_adj(edges, weighted)
L139 def get_sp_adj_only_new(edges, time, weighted)
L142 def normalize_adj(adj, num_nodes)
L169 def make_sparse_eye(size)
L176 def get_all_non_existing_edges(adj, tot_nodes)
L195 def get_non_existing_edges(adj, number, tot_nodes, smart_sampling, existing_nodes=None)
L208 def sample_edges(num_edges)
L220 def sample_edges(num_edges)
L254 def get_edges_ids(sp_idx, tot_nodes)
```

### trainer.py

- Imports: logger, numpy, pandas, time, torch, utils

```text
L8 class Trainer()
L9 def __init__(self, args, splitter, gcn, classifier, comp_loss, dataset, num_classes)
L30 def init_optimizers(self, args)
L38 def save_checkpoint(self, state, filename='checkpoint.pth.tar')
L41 def load_checkpoint(self, filename, model)
L56 def train(self)
L85 def run_epoch(self, split, epoch, set_name, grad)
L118 def predict(self, hist_adj_list, hist_ndFeats_list, node_indices, mask_list)
L132 def gather_node_embs(self, nodes_embs, node_indices)
L139 def optim_step(self, loss)
L151 def prepare_sample(self, sample)
L175 def prepare_static_sample(self, sample)
L189 def ignore_batch_dim(self, adj)
L195 def save_node_embs_csv(self, nodes_embs, indexes, file_name)
```

### uc_irv_mess_dl.py

- Imports: os, tarfile, torch, utils

```text
L9 class Uc_Irvine_Message_Dataset()
L10 def __init__(self, args)
L18 def load_edges(self, args, tar_archive)
```

### utils.py

- Imports: argparse, math, numpy, random, time, torch, yaml

```text
L9 def pad_with_last_col(matrix, cols)
L15 def pad_with_last_val(vect, k)
L25 def sparse_prepare_tensor(tensor, torch_size, ignore_batch_dim=True)
L33 def sp_ignore_batch_dim(tensor_dict)
L38 def aggregate_by_time(time_vector, time_win_aggr)
L43 def sort_by_time(data, time_col)
L48 def print_sp_tensor(sp_tensor, size)
L51 def reset_param(t)
L55 def make_sparse_tensor(adj, tensor_type, torch_size)
L75 def sp_to_dict(sp_tensor)
L79 class Namespace(object)
L83 def __init__(self, adict)
L86 def set_seeds(rank)
L95 def random_param_value(param, param_min, param_max, type='int')
L107 def load_data(file)
L113 def load_data_from_tar(file, tar_archive, replace_unknow=False, starting_line=1, sep=',', type_fn=float, tensor_const=torch.DoubleTensor)
L128 def create_parser()
L133 def parse_args(parser)
```
