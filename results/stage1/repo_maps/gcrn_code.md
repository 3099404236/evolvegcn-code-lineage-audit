# gcrn_code repo map

- Role: THIRD_PARTY_GCRN_REIMPLEMENTATION
- Paper: Structured Sequence Modeling with Graph Convolutional Recurrent Networks
- Repository: https://github.com/Zhangyang823/gconvRNN.git
- Locked commit: `799bfb539778b724736dceabcf1e3621aa1cfee1`
- Commit date: 2020-01-09T15:26:53+08:00
- Requested cutoff: 2017-01-01T00:00:00Z
- Code/config files: 7

## File tree

```text
aaa.py
config.py
gcrn_main.py
graph.py
model.py
trainer.py
utils.py
```

## Python symbols

### aaa.py

- Imports: cPickle

### config.py

- Imports: argparse

```text
L12 def str2bool(v)
L15 def add_argument_group(name)
L64 def get_config()
```

### gcrn_main.py

- Imports: config, numpy, sys, tensorflow, trainer, utils

```text
L12 def main(_)
```

### graph.py

- Imports: matplotlib.pyplot, numpy, scipy.sparse, scipy.sparse.linalg, scipy.spatial.distance, sklearn.metrics, sklearn.neighbors

```text
L10 def grid(m, dtype=np.float32)
L22 def distance_scipy_spatial(z, k=4, metric='euclidean')
L33 def distance_sklearn_metrics(z, k=4, metric='euclidean')
L44 def distance_threshold_sklearn_metrics(z, threshold=0.9, metric='euclidean')
L63 def distance_lshforest(z, k=4, metric='cosine')
L76 def adjacency(dist, idx, n_nodes=None)
L115 def replace_random_edges(A, noise_level)
L146 def laplacian(W, normalized=True)
L168 def lmax(L, normalized=True)
L177 def fourier(L, algo='eigh', k=1)
L180 def sort(lamb, U)
L198 def plot_spectrum(L, algo='eig')
L213 def lanczos(L, X, K)
L222 def basis(L, X, K)
L241 def diag_H(a, b, K)
L261 def rescale_L(L, lmax=2)
L274 def chebyshev(L, X, K)
```

### model.py

- Imports: IPython, collections, graph, numpy, scipy.io, scipy.sparse, tensorflow, tensorflow.python.ops.rnn_cell_impl, utils

```text
L29 def cheby_conv(x, L, lmax, feat_out, K, W)
L54 def concat(x, x_)
L79 class LSTMStateTuple(_LSTMStateTuple)
L83 def dtype(self)
L89 class gconvLSTMCell(RNNCell)
L90 def __init__(self, num_units, forget_bias=1.0, state_is_tuple=True, activation=None, reuse=None, laplacian=None, lmax=None, K=None, feat_in=None, nNode=None)
L108 def state_size(self)
L112 def output_size(self)
L115 def zero_state(self, batch_size, dtype)
L122 def __call__(self, inputs, state, scope=None)
L224 class Model(object)
L232 def __init__(self, config, laplacian, lmax)
L259 def _build_placeholders(self)
L281 def _build_model(self, reuse=None)
L330 def _build_loss(self)
L351 def _build_steps(self)
L352 def run(sess, feed_dict, fetch, summary_op, summary_writer, output_op=None, output_img=None)
L367 def train(sess, feed_dict, summary_writer=None, with_output=False)
L377 def test(sess, feed_dict, summary_writer=None, with_output=False)
L387 def _build_optim(self)
L388 def minimize(loss, step, var_list, learning_rate, optimizer)
```

### trainer.py

- Imports: graph, model, numpy, os, scipy, six.moves, tensorflow, tqdm, utils

```text
L24 class Trainer(object)
L25 def __init__(self, config, rng)
L81 def train(self)
L130 def test(self)
L166 def _get_summary_writer(self, result)
```

### utils.py

- Imports: IPython, datetime, json, math, numpy, os, pickle, scipy.sparse, tensorflow, tensorflow.contrib.slim

```text
L15 def save_config(model_dir, config)
L27 def get_time()
L31 def show_all_variables()
L36 def prepare_dirs(config)
L51 def pklLoad(fname)
L59 def pklSave(fname, obj)
L64 def convert_to_one_hot(a, max_val=None)
L71 class BatchLoader(object)
L72 def __init__(self, data_dir, dataset_name, batch_size, seq_length)
L138 def next_batch(self, split_idx)
L147 def reset_batch_pointer(self, split_idx, batch_idx=None)
L152 def text_to_tensor(self, input_files, vocab_fname, tensor_fname, Adj_fname)
```
