# gcn repo map

- Role: USES
- Paper: Semi-Supervised Classification with Graph Convolutional Networks
- Repository: https://github.com/tkipf/gcn.git
- Locked commit: `78ad09243b408dfb10480e23be3971be31b228d1`
- Commit date: 2016-12-03T09:23:50+01:00
- Requested cutoff: 2017-01-01T00:00:00Z
- Code/config files: 8

## File tree

```text
gcn/__init__.py
gcn/inits.py
gcn/layers.py
gcn/metrics.py
gcn/models.py
gcn/train.py
gcn/utils.py
setup.py
```

## Python symbols

### gcn/__init__.py

- Imports: __future__

### gcn/inits.py

- Imports: numpy, tensorflow

```text
L5 def uniform(shape, scale=0.05, name=None)
L11 def glorot(shape, name=None)
L18 def zeros(shape, name=None)
L24 def ones(shape, name=None)
```

### gcn/layers.py

- Imports: gcn.inits, tensorflow

```text
L11 def get_layer_uid(layer_name='')
L21 def sparse_dropout(x, keep_prob, noise_shape)
L30 def dot(x, y, sparse=False)
L39 class Layer(object)
L54 def __init__(self, **kwargs)
L68 def _call(self, inputs)
L71 def __call__(self, inputs)
L80 def _log_vars(self)
L85 class Dense(Layer)
L87 def __init__(self, input_dim, output_dim, placeholders, dropout=0.0, sparse_inputs=False, act=tf.nn.relu, bias=False, featureless=False, **kwargs)
L113 def _call(self, inputs)
L132 class GraphConvolution(Layer)
L134 def __init__(self, input_dim, output_dim, placeholders, dropout=0.0, sparse_inputs=False, act=tf.nn.relu, bias=False, featureless=False, **kwargs)
L163 def _call(self, inputs)
```

### gcn/metrics.py

- Imports: tensorflow

```text
L4 def masked_softmax_cross_entropy(preds, labels, mask)
L13 def masked_accuracy(preds, labels, mask)
```

### gcn/models.py

- Imports: gcn.layers, gcn.metrics

```text
L8 class Model(object)
L9 def __init__(self, **kwargs)
L38 def _build(self)
L41 def build(self)
L63 def predict(self)
L66 def _loss(self)
L69 def _accuracy(self)
L72 def save(self, sess=None)
L79 def load(self, sess=None)
L88 class MLP(Model)
L89 def __init__(self, placeholders, input_dim, **kwargs)
L102 def _loss(self)
L111 def _accuracy(self)
L115 def _build(self)
L131 def predict(self)
L135 class GCN(Model)
L136 def __init__(self, placeholders, input_dim, **kwargs)
L149 def _loss(self)
L158 def _accuracy(self)
L162 def _build(self)
L179 def predict(self)
```

### gcn/train.py

- Imports: __future__, gcn.models, gcn.utils, tensorflow, time

```text
L66 def evaluate(features, support, labels, mask, placeholders)
```

### gcn/utils.py

- Imports: cPickle, networkx, numpy, scipy.sparse, scipy.sparse.linalg.eigen.arpack

```text
L8 def parse_index_file(filename)
L16 def sample_mask(idx, l)
L23 def load_data(dataset_str)
L69 def sparse_to_tuple(sparse_mx)
L71 def to_tuple(mx)
L88 def preprocess_features(features)
L98 def normalize_adj(adj)
L108 def preprocess_adj(adj)
L114 def construct_feed_dict(features, support, labels, labels_mask, placeholders)
L125 def chebyshev_polynomials(adj, k)
L138 def chebyshev_recurrence(t_k_minus_one, t_k_minus_two, scaled_lap)
```

### setup.py

- Imports: setuptools
