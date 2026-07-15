# dynamicgem repo map

- Role: COMPARES_WITH
- Paper: DynGEM and dyngraph2vec
- Repository: https://github.com/palash1992/DynamicGEM.git
- Locked commit: `66a296b2c73cdbba503cee54d260bdc1e5d0559c`
- Commit date: 2019-05-09T00:02:55-07:00
- Requested cutoff: 2019-07-01T00:00:00Z
- Code/config files: 146

## File tree

```text
__init__.py
dynamicgem/__init__.py
dynamicgem/dynamictriad/__init__.py
dynamicgem/dynamictriad/__main__.py
dynamicgem/dynamictriad/build.sh
dynamicgem/dynamictriad/core/__init__.py
dynamicgem/dynamictriad/core/algorithm/__init__.py
dynamicgem/dynamictriad/core/algorithm/boost_python_omp.h
dynamicgem/dynamictriad/core/algorithm/build/CMakeFiles/3.5.1/CompilerIdC/CMakeCCompilerId.c
dynamicgem/dynamictriad/core/algorithm/build/CMakeFiles/3.5.1/CompilerIdCXX/CMakeCXXCompilerId.cpp
dynamicgem/dynamictriad/core/algorithm/build/CMakeFiles/feature_tests.c
dynamicgem/dynamictriad/core/algorithm/dynamic_triad.py
dynamicgem/dynamictriad/core/algorithm/dynamic_triad_cimpl.cpp
dynamicgem/dynamictriad/core/algorithm/embutils.py
dynamicgem/dynamictriad/core/algorithm/samplers/__init__.py
dynamicgem/dynamictriad/core/algorithm/samplers/pos_neg.py
dynamicgem/dynamictriad/core/algorithm/samplers/pos_neg_tri.py
dynamicgem/dynamictriad/core/algorithm/samplers/sampler.py
dynamicgem/dynamictriad/core/cython_src/__init__.py
dynamicgem/dynamictriad/core/cython_src/utils_cy.pyx
dynamicgem/dynamictriad/core/dataset/__init__.py
dynamicgem/dynamictriad/core/dataset/adjlist.py
dynamicgem/dynamictriad/core/dataset/citation.py
dynamicgem/dynamictriad/core/dataset/dataset_utils.py
dynamicgem/dynamictriad/core/gconfig.py
dynamicgem/dynamictriad/core/gconv.py
dynamicgem/dynamictriad/core/graph/_test_graph.cpp
dynamicgem/dynamictriad/core/graph/defs.h
dynamicgem/dynamictriad/core/graph/exception.cpp
dynamicgem/dynamictriad/core/graph/exception.h
dynamicgem/dynamictriad/core/graph/graph.cpp
dynamicgem/dynamictriad/core/graph/graph.h
dynamicgem/dynamictriad/core/graph/graph_pywrapper.cpp
dynamicgem/dynamictriad/core/graph/graph_pywrapper.h
dynamicgem/dynamictriad/core/graph/ioutils.cpp
dynamicgem/dynamictriad/core/graph/ioutils.h
dynamicgem/dynamictriad/core/graph/nodemap.cpp
dynamicgem/dynamictriad/core/graph/nodemap.h
dynamicgem/dynamictriad/core/graph/nodeset.cpp
dynamicgem/dynamictriad/core/graph/nodeset.h
dynamicgem/dynamictriad/core/graph/types.cpp
dynamicgem/dynamictriad/core/graph/types.h
dynamicgem/dynamictriad/core/graph/utils.cpp
dynamicgem/dynamictriad/core/graph/utils.h
dynamicgem/dynamictriad/core/graphtool_utils.py
dynamicgem/dynamictriad/core/kerasext/__init__.py
dynamicgem/dynamictriad/core/kerasext/debug/__init__.py
dynamicgem/dynamictriad/core/kerasext/debug/finite_number_check.py
dynamicgem/dynamictriad/core/kerasext/keras_backend_patches/__init__.py
dynamicgem/dynamictriad/core/kerasext/keras_backend_patches/tensorflow_patches.py
dynamicgem/dynamictriad/core/kerasext/keras_backend_patches/theano_patches.py
dynamicgem/dynamictriad/core/mygraph-build/CMakeFiles/3.5.1/CompilerIdC/CMakeCCompilerId.c
dynamicgem/dynamictriad/core/mygraph-build/CMakeFiles/3.5.1/CompilerIdCXX/CMakeCXXCompilerId.cpp
dynamicgem/dynamictriad/core/mygraph-build/CMakeFiles/feature_tests.c
dynamicgem/dynamictriad/core/mygraph_utils.py
dynamicgem/dynamictriad/core/utils.py
dynamicgem/dynamictriad/core/utils_py.py
dynamicgem/dynamictriad/docs/_config.yml
dynamicgem/dynamictriad/scripts/__init__.py
dynamicgem/dynamictriad/scripts/academic2adjlist.py
dynamicgem/dynamictriad/scripts/demo.sh
dynamicgem/dynamictriad/scripts/demo_raw.sh
dynamicgem/dynamictriad/scripts/stdtests.py
dynamicgem/dynamictriad/scripts/test.py
dynamicgem/embedding/__init__.py
dynamicgem/embedding/ae_static.py
dynamicgem/embedding/dnn_utils.py
dynamicgem/embedding/dynAE.py
dynamicgem/embedding/dynAERNN.py
dynamicgem/embedding/dynamic_graph_embedding.py
dynamicgem/embedding/dynamicTriad.py
dynamicgem/embedding/dynRNN.py
dynamicgem/embedding/dynSDNE.py
dynamicgem/embedding/graphFac_dynamic.py
dynamicgem/embedding/sdne_dynamic.py
dynamicgem/embedding/sdne_utils.py
dynamicgem/embedding/static_graph_embedding.py
dynamicgem/embedding/TIMERS.py
dynamicgem/evaluation/__init__.py
dynamicgem/evaluation/evaluate_graph_reconstruction.py
dynamicgem/evaluation/evaluate_link_prediction.py
dynamicgem/evaluation/metrics.py
dynamicgem/evaluation/standardTest.py
dynamicgem/evaluation/visualize_embedding.py
dynamicgem/experiments/exp.py
dynamicgem/graph_generation/__init__.py
dynamicgem/graph_generation/createHepTHCollabNet_nx.py
dynamicgem/graph_generation/dynamic_military_call_graph.py
dynamicgem/graph_generation/dynamic_military_call_graph_v1.py
dynamicgem/graph_generation/dynamic_SBM_graph.py
dynamicgem/graph_generation/getAS_nx.py
dynamicgem/graph_generation/motivation.py
dynamicgem/graph_generation/SBM_graph.py
dynamicgem/graph_generation/SBM_node_migration.py
dynamicgem/graph_generation/static_military_call_graph.py
dynamicgem/graph_generation/static_military_call_graph_v1.py
dynamicgem/graph_generation/static_military_call_graph_v2.py
dynamicgem/graph_generation/testgraphgen.py
dynamicgem/graphs/graphstats.py
dynamicgem/TIMERS/deltaA.m
dynamicgem/TIMERS/deltaA_AS.m
dynamicgem/TIMERS/deltaA_sbm.m
dynamicgem/TIMERS/getAddedEdge.m
dynamicgem/TIMERS/hashmapping.m
dynamicgem/TIMERS/hashmapping_AS.m
dynamicgem/TIMERS/hashmapping_sbm.m
dynamicgem/TIMERS/Obj.m
dynamicgem/TIMERS/Obj_SimChange.m
dynamicgem/TIMERS/parseData.m
dynamicgem/TIMERS/parseData_AS.m
dynamicgem/TIMERS/parseData_sbm.m
dynamicgem/TIMERS/Random_Com.m
dynamicgem/TIMERS/RefineBound.m
dynamicgem/TIMERS/splitData.m
dynamicgem/TIMERS/splitData_AS.m
dynamicgem/TIMERS/splitData_sbm.m
dynamicgem/TIMERS/TIMERS.m
dynamicgem/TIMERS/TIMERS_academic.m
dynamicgem/TIMERS/TIMERS_ALL/for_redistribution_files_only/setup.py
dynamicgem/TIMERS/TIMERS_ALL/for_redistribution_files_only/TIMERS_ALL/__init__.py
dynamicgem/TIMERS/TIMERS_AS.m
dynamicgem/TIMERS/TIMERS_backup.m
dynamicgem/TIMERS/TIMERS_hep.m
dynamicgem/TIMERS/TIMERS_Sample.m
dynamicgem/TIMERS/TIMERS_Sample_modified.m
dynamicgem/TIMERS/TIMERS_sbm_cd.m
dynamicgem/TIMERS/TRIP.m
dynamicgem/utils/__init__.py
dynamicgem/utils/dataprep_util.py
dynamicgem/utils/embed_util.py
dynamicgem/utils/evaluation_util.py
dynamicgem/utils/fig_util.py
dynamicgem/utils/graph_util.py
dynamicgem/utils/plot_util.py
dynamicgem/utils/ts_utils.py
dynamicgem/visualization/__init__.py
dynamicgem/visualization/plot_dynamic_embedding.py
dynamicgem/visualization/plot_dynamic_sbm_embedding.py
dynamicgem/visualization/plot_static_embedding.py
example/example.py
example/test_ae_static.py
example/test_dynAE.py
example/test_dynAERNN.py
example/test_dynRNN.py
example/test_timers.py
setup.py
```

## Python symbols

### __init__.py


### dynamicgem/__init__.py


### dynamicgem/dynamictriad/__init__.py


### dynamicgem/dynamictriad/__main__.py

- Imports: __future__, core

### dynamicgem/dynamictriad/core/__init__.py

- Imports: __future__, algorithm.embutils, argparse, dataset.dataset_utils, importlib, os, os.path, six.moves, sys, time

```text
L7 def main()
L53 def load_trainmod(modname)
L57 def load_datamod(modname)
L61 def load_or_update_cache(ds, cachefn)
L81 def export(vertices, data, outdir)
```

### dynamicgem/dynamictriad/core/algorithm/__init__.py


### dynamicgem/dynamictriad/core/algorithm/dynamic_triad.py

- Imports: __future__, dynamicgem.dynamictriad.core, dynamicgem.dynamictriad.core.algorithm.dynamic_triad_cimpl, dynamicgem.dynamictriad.core.algorithm.embutils, dynamicgem.dynamictriad.core.algorithm.samplers.pos_neg_tri, dynamicgem.dynamictriad.core.kerasext, keras, keras.backend, math, numpy, sklearn.cross_validation, sklearn.model_selection, sys, warnings

```text
L27 class Model(Sampler, TrainFlow, WithData, Validator)
L28 def __init__(self, ds, pretrain_size=10, embdim=16, beta=None, lr=0.1, batchsize=None, sampling_args=None)
L48 def name(self)
L52 def dataset(self)
L56 def pretrain(self)
L64 def online(self)
L71 def verbose(self, inputs)
L76 def make_pretrain(self)
L173 def make_online(self)
L216 def save_model(self, copy=True)
L227 def restore_model(self, model, begin=None, end=None, copy=True)
L244 def pretrain_begin(self, begin, end)
L252 def pretrain_begin_iteration(self)
L263 def pretrain_end_iteration(self)
L267 def pretrain_end(self)
L271 def online_begin(self, begin, end)
L282 def online_end(self)
L288 def make_pretrain_input(self, batch)
L299 def make_online_input(self, batch)
L308 def __emcoef_cimpl(self, data)
L319 def __emcoef_pyimpl(self, data)
L334 def __emcoef(self, data)
L353 def __emcoef_monitor(reportq)
L365 def __emcoef_calculator_factory(self, timestep)
L377 def emcoef_calc(procinfo, data, reportq)
L389 def x(a, b, c)
L393 def P(a, b, c)
```

### dynamicgem/dynamictriad/core/algorithm/embutils.py

- Imports: __future__, collections, copy, core, numpy, sklearn.cross_validation, sklearn.linear_model, sklearn.metrics, sklearn.model_selection

```text
L16 class WithData(object)
L18 def dataset(self)
L22 class TrainFlow(utils.Archivable, WithData)
L23 def __init__(self, **flowargs)
L37 def __add_history(self, hist)
L54 def start_training(self, begin, end)
L61 def stop_training(self)
L66 def cur_train_begin(self)
L72 def cur_train_end(self)
L78 def init_train_begin(self)
L84 def init_train_end(self)
L90 def last_train_begin(self)
L96 def last_train_end(self)
L102 def flowargs(self)
L106 def is_training(self)
L109 def embeddings_at(self, step, allow_missing=False, default=None)
L119 def make_features(self, samples)
L129 def clear(self)
L135 def slim_storage(self, keep_size)
L141 def export(self)
L148 def archive(self, name=None, copy=True)
L165 def load_archive(self, ar, copy=True, name=None)
L186 def __check_flowargs(self, old_args)
L194 def save_model(self, copy=True)
L202 def restore_model(self, model, begin=None, end=None, copy=True)
L219 class TrainFlowView(TrainFlow, WithData)
L220 def __init__(self, **flowargs)
L223 def start_training(self, begin, end)
L226 def stop_training(self)
L230 def dataset(self)
L237 class Validator(object)
L241 def __task_handler(self)
L250 def _validate_link_reconstruction(self, samples, lbs)
L276 def _validate_node_classify(self, samples, lbs)
L296 def __none(self, samples, lbs)
L299 def __unknown(self, samples, lbs)
L302 def validate(self, task, samples, lbs)
```

### dynamicgem/dynamictriad/core/algorithm/samplers/__init__.py


### dynamicgem/dynamictriad/core/algorithm/samplers/pos_neg.py

- Imports: , __future__, core, core.algorithm.embutils, numpy, random

```text
L12 class Sampler(sampler.Sampler, WithData)
L13 def __init__(self, **kwargs)
L23 def __make_pos(self, begin, end)
L50 def pretrain_begin(self, begin, end)
L55 def pretrain_end(self)
L58 def __make_neg(self, posdata, negdup=1)
L101 def pretrain_begin_iteration(self)
L105 def pretrain_end_iteration(self)
L108 def online_begin(self, begin, end)
L113 def online_end(self)
L116 def online_begin_iteration(self)
L120 def online_end_iteration(self)
L123 def make_pretrain_input(self, batch)
L136 def make_online_input(self, batch)
L147 def _make_rep_cache(self, k)
L154 def _rep_cache(self, k)
L159 def shuffle_sample(self)
L165 def batches(self, batchsize)
L172 def sample_size(self)
```

### dynamicgem/dynamictriad/core/algorithm/samplers/pos_neg_tri.py

- Imports: , __future__, collections, core, core.algorithm.embutils, core.gconfig, sys

```text
L21 class Sampler(pos_neg.Sampler, WithData)
L23 def __init__(self, **kwargs)
L35 def pretrain_begin_iteration(self)
L74 def _triag_cache(self, k, knode, onode)
L85 def _make_triag_cache(self, t)
L109 def make_pretrain_input(self, batch)
L115 def __sample_uncached_monitor(reportq)
L142 def __uncached_sampler_factory(self)
L159 def __sample_uncached(process, data, reportq)
L178 def __sample_one_uncached(data, nodenames, name2idx, mygraphs, localstep)
L249 def __debug_and_count_triangles(self, nodenames)
```

### dynamicgem/dynamictriad/core/algorithm/samplers/sampler.py

- Imports: __future__

```text
L4 class Sampler(object)
L5 def pretrain_begin(self, begin, end)
L8 def pretrain_end(self)
L11 def pretrain_begin_iteration(self)
L14 def pretrain_end_iteration(self)
L17 def online_begin(self, begin, end)
L20 def online_end(self)
L23 def online_begin_iteration(self)
L26 def online_end_iteration(self)
L29 def make_pretrain_input(self, batch)
L32 def make_online_input(self, batch)
L35 def shuffle_sample(self)
L38 def batches(self, batchsize)
L41 def sample_size(self)
```

### dynamicgem/dynamictriad/core/cython_src/__init__.py


### dynamicgem/dynamictriad/core/dataset/__init__.py


### dynamicgem/dynamictriad/core/dataset/adjlist.py

- Imports: , __future__, dynamicgem.dynamictriad.core.dataset.dataset_utils

```text
L8 class Dataset(DatasetBase)
L10 def inittime(self)
L13 def __init__(self, datafn, localtime, nsteps, stepsize, stepstride, offset=0, dataname=None)
L22 def name(self)
L26 def _time2unit(self, tm)
L29 def _unit2time(self, unit)
L32 def __check_vertices(self, vs)
L38 def _load_unit_graph(self, tm)
L52 def _merge_unit_graphs(self, graphs, curstep)
L66 def archive(self, name=None)
L70 def load_archive(self, ar, copy=False, name=None)
```

### dynamicgem/dynamictriad/core/dataset/citation.py

- Imports: __future__, collections, core, core.gconfig, dataset_utils, numpy, re, six.moves

```text
L13 class Dataset(DatasetBase)
L15 def inittime(self)
L18 def __init__(self, datafn, localyear=None, nsteps=None, stepsize=None, stepstride=None, offset=0, dataname=None)
L37 def name(self)
L41 def _time2unit(self, tm)
L44 def _unit2time(self, unit)
L48 def _load_unit_graph(self, tm)
L54 def _merge_unit_graphs(self, graphs, curstep)
L65 def _full_archive(self, name=None)
L69 def archive(self, name=None)
L79 def load_archive(self, ar, copy=False, name=None)
L91 def manual_features(self)
L95 def data(self)
L99 def __label_vertices(feats, featnames, confdata)
L121 def __vertex_raw_labels(self, return_name=False)
L205 def vertex_labels(self, target=4, return_name=False)
L214 def mapper(x)
```

### dynamicgem/dynamictriad/core/dataset/dataset_utils.py

- Imports: __future__, collections, dynamicgem.dynamictriad.core, numpy, os, random, six.moves

```text
L13 class Timeline(utils.Archivable)
L14 def __init__(self, inittime, stepsize, stepstride)
L19 def time2step(self, tm)
L26 def step2time(self, step)
L30 def _step2unit(self, step)
L33 def _unit2step(self, unit)
L36 def _time2unit(self, step)
L39 def _unit2time(self, unit)
L46 class Archive(utils.Archivable)
L47 def _archive_args(self)
L50 def archive(self, name=None)
L61 def from_archive(cls, ar, copy=False, name=None)
L73 class Cache(utils.Archivable)
L74 def _cache_args(self)
L77 def is_compatible(self, args)
L81 def _full_archive(self, name=None)
L84 def cache(self)
L87 def load_cache(self, args, datagen)
L94 class DynamicGraph(Timeline, utils.Archivable)
L95 def __init__(self, inittime, localtime, nsteps, stepsize, stepstride, stepoffset)
L112 def mygraphs(self)
L116 def gtgraphs(self)
L120 def nsize(self)
L124 def _load_graph(self, step)
L131 def _load_unit_graph(self, tm)
L134 def _merge_unit_graphs(self, graphs, curstep)
L138 def archive(self, name=None)
L150 def load_archive(self, ar, copy=False, name=None)
L161 class TestSampler(object)
L163 def vertex_labels(self)
L166 def vertex_raw_labels(self)
L169 def vertex_static_labels(self)
L174 def __stratified_sample_size(size, possize, negsize)
L185 def __task_handler(self)
L197 def _sample_order_links(self, begin, end, size=None, intv=0, name='')
L200 def nodeitr()
L223 def _sample_link_reconstruction(self, begin, end, size=None, negdup=1, intv=0, name='')
L269 def _sample_link_prediction(self, begin, end, size=None, name='')
L273 def _sample_node_classify(self, begin, end, size=None, intv=0, name='')
L293 def _sample_node_predict(self, begin, end, size=None, name='')
L296 def _sample_changed_link_classify(self, begin, end, size=None, intv=0, name='')
L304 def edge_set(g)
L342 def _sample_changed_link_prediction(self, begin, end, size, name='')
L345 def __none(self, begin, end, size=None)
L348 def __unknown(self, begin, end, size=None, name='')
L351 def sample_test_data(self, task, begin, end, size=None)
L355 class DatasetBase(DynamicGraph, Archive, Cache, TestSampler)
L359 def inittime(self)
L362 def _archive_args(self)
L365 def _cache_args(self)
L375 def __init__(self, datafn, localtime, nsteps, stepsize=5, stepstride=1, offset=0, dataname=None)
```

### dynamicgem/dynamictriad/core/gconfig.py


### dynamicgem/dynamictriad/core/gconv.py

- Imports: __future__, ctypes, dynamicgem.dynamictriad.core.graphtool_utils, dynamicgem.dynamictriad.core.mygraph, dynamicgem.dynamictriad.core.mygraph_utils, dynamicgem.dynamictriad.core.utils, os

```text
L13 def graphtool2mygraph(g, **_)
L56 def mygraph2graphtool(g, convert_to=None, **_)
```

### dynamicgem/dynamictriad/core/graphtool_utils.py

- Imports: __future__, collections, dynamicgem.dynamictriad.core.utils, graph_tool, itertools, numpy

```text
L16 def type2python(tp)
L27 def python2type(tp)
L38 def graph_summary(g)
L43 def load_edge_list(fn, directed=True, nodename=None, nametype='string', convert_to=None)
L91 def load_mygraph_core(vertices, vid2elist, directed=True, nametype=None, weighttype=None, convert_to=None, check=True)
L171 def load_mygraph(fn, directed=True, nodename=None, nametype='string', convert_to=None)
L185 def str2elist(s)
L267 def load_graph(fn, fmt='mygraph', directed=None, nodename=None, nametype='string', convert_to=None)
L276 def save_graph(g, fn, fmt='adjlist', weight=None)
L287 def save_adjlist(g, fn, weight=None)
L305 def save_edgelist(g, fn, weight=None)
L318 def save_TNE(g, fn, weight=None)
L350 def merge_graph(graphs, rawnames, weights=None, directed=False, name_type=None, weight_type=None)
```

### dynamicgem/dynamictriad/core/kerasext/__init__.py


### dynamicgem/dynamictriad/core/kerasext/debug/__init__.py


### dynamicgem/dynamictriad/core/kerasext/debug/finite_number_check.py

- Imports: keras.backend, tensorflow.python

### dynamicgem/dynamictriad/core/kerasext/keras_backend_patches/__init__.py

- Imports: , __future__, keras.backend, warnings

### dynamicgem/dynamictriad/core/kerasext/keras_backend_patches/tensorflow_patches.py

- Imports: tensorflow

```text
L4 def gather_nd(param, indices)
L8 def slice(input, begin, size)
L12 def log_softmax(logits, axis=-1)
```

### dynamicgem/dynamictriad/core/kerasext/keras_backend_patches/theano_patches.py

- Imports: theano

```text
L4 def choose(a, choices, out=None, mode='raise')
L8 def tensordot(a, b, axes=2)
L12 def arange(start, stop=None, step=1, dtype=None)
L16 def logsoftmax(c)
L20 def var(inpt, axis=None, keepdims=False)
L24 def eye(n, m=None, k=0, dtype=None)
L28 def gamma(a)
L32 def pool2d_raw(inpt, ds, ignore_border=False, st=None, padding=(0, 0), mode='max')
```

### dynamicgem/dynamictriad/core/mygraph_utils.py

- Imports: __future__, ctypes, dynamicgem.dynamictriad.core.mygraph, itertools, math, os

```text
L10 def type2python(tp)
L21 def python2type(tp)
L33 def format_type(tp)
L49 def save_graph(g, fn, fmt='adjlist')
L61 def save_adjlist(g, fn)
L75 def load_adjlist(fn, node_type='string', weight_type='float')
```

### dynamicgem/dynamictriad/core/utils.py

- Imports: Cython.Build, contextlib, dill, distutils.core, dynamicgem.dynamictriad.core, dynamicgem.dynamictriad.core.utils_py, itertools, math, multiprocessing, os, sys, utils_cy

```text
L39 def func_wrapper(args)
L44 class ParMap(object)
L50 def __init__(self, work, monitor=None, njobs=mp.cpu_count(), maxtasksperchild=100)
L58 def close(self)
L64 def __del__(self)
L68 def njobs(self)
L72 def njobs(self, n)
L76 def default_chunk(self, dlen)
L79 def run(self, data, chunk=None, shuffle=False)
L94 def run_slices(self, slices)
```

### dynamicgem/dynamictriad/core/utils_py.py

- Imports: __future__, collections, copy, numpy, random

```text
L8 class KeyDefaultDict(defaultdict)
L9 def __missing__(self, key)
L17 def slice_sample(sample, chunk=None, nslice=None)
L35 def islice_sample(sample, chunk=None, nslice=None)
L50 def apply_order(sample, order)
L54 def shuffle_sample(sample, return_order=False)
L67 class Archivable(object)
L68 def archive(self, name=None, copy=True)
L71 def load_archive(self, ar, copy=True, name=None)
L75 class OffsetList(Archivable)
L76 def __init__(self, offset, length, datasrc, copy=True, managed=None)
L98 def __len__(self)
L101 def __normalize_slice(self, slc)
L113 def __normalize_neg_index(self, idx)
L119 def __setitem__(self, key, item)
L139 def __getitem__(self, key)
L161 def __array__(self)
L166 def __iter__(self)
L171 def __next__(self)
L174 def append(self, item)
L180 def extend(self, lst)
L186 def next(self)
L193 def _load_item(self, step)
L201 def _store_item(self, step, itm)
L205 def archive(self, name=None, copy=True)
L219 def load_archive(self, ar, copy=False, name=None)
L228 def group_by(data, key=lambda x: x)
L241 def crandint(ub)
```

### dynamicgem/dynamictriad/scripts/__init__.py


### dynamicgem/dynamictriad/scripts/academic2adjlist.py

- Imports: __future__, core, os, regex, six.moves, sys

### dynamicgem/dynamictriad/scripts/stdtests.py

- Imports: __future__, argparse, core, importlib, numpy, os, os.path, random, six.moves, sklearn, sklearn.cross_validation, sklearn.linear_model, sklearn.metrics, sklearn.model_selection, sys

```text
L28 class StdTests(object)
L29 def __init__(self, ds, emb, **kwargs)
L38 def __make_classifier(self)
L48 def __classify(self, feat, lbs)
L79 def __classify_multifeat(self, feat, lbs, decision_func=None)
L82 def decision_func(model, feat)
L126 class ResultPresenter(object)
L127 def __init__(self)
L130 def add_result(self, res)
L136 def show_result(self)
L143 def node_classify(self, ds, emb, scale=None, intv=0, repeat=1)
L166 def all_link_predict(self, ds, emb, intv=0, repeat=1)
L178 def changed_link_predict(self, ds, emb, intv=0, repeat=1)
L189 def run_tests(self, tests, repeat=1)
L234 def load_datamod(modname)
L239 def load_or_update_cache(ds, cacheprefix)
L257 def load_embedding(fn, vs)
```

### dynamicgem/dynamictriad/scripts/test.py

- Imports: core, core.algorithm.dynamic_triad_cimpl, core.mygraph, os, sys

### dynamicgem/embedding/__init__.py


### dynamicgem/embedding/ae_static.py

- Imports: argparse, dynamicgem.evaluation, dynamicgem.graph_generation, dynamicgem.utils, joblib, keras, keras.layers, keras.models, keras.optimizers, matplotlib, matplotlib.pyplot, networkx, operator, os, pdb, sdne_utils, static_graph_embedding, sys, tensorflow, time

```text
L33 class AE(StaticGraphEmbedding)
L35 def __init__(self, d, *hyper_dict, **kwargs)
L74 def get_method_name(self)
L77 def get_method_summary(self)
L80 def learn_embeddings(self, graph=None, edge_f=None)
L120 def weighted_mse_x(y_true, y_pred)
L177 def get_embedding(self, filesuffix=None)
L182 def get_edge_weight(self, i, j, embed=None, filesuffix=None)
L194 def get_reconstructed_adj(self, embed=None, node_l=None, filesuffix=None)
L203 def get_reconst_from_embed(self, embed, node_l=None, filesuffix=None)
L231 def predict_next_adj(self, node_l=None)
```

### dynamicgem/embedding/dnn_utils.py

- Imports: keras.backend, keras.layers, keras.layers.advanced_activations, keras.models, keras.regularizers, networkx, numpy, pdb

```text
L11 def model_batch_predictor(model, X, batch_size)
L42 def model_batch_predictor_dynrnn(model, graphs, batch_size)
L93 def model_batch_predictor_dynrnn_v2(model, graphs, batch_size)
L144 def model_batch_predictor_dynaernn(model, graphs, batch_size)
L191 def model_batch_predictor_dynae_v2(model, graphs, batch_size)
L242 def model_batch_predictor_dynae(model, graphs, batch_size)
L299 def batch_generator_dynae(graphs, beta, batch_size, look_back, shuffle)
L347 def batch_generator_dynrnn(graphs, beta, batch_size, look_back, shuffle)
L390 def batch_generator_dynaernn(graphs, beta, batch_size, look_back, shuffle)
L433 def batch_generator_sdne(X, beta, batch_size, shuffle)
L465 def get_encoder(node_num, d, n_units, nu1, nu2, activation_fn)
L482 def get_encoder_dynaernn(node_num, d, n_units, nu1, nu2, activation_fn)
L499 def get_decoder(node_num, d, n_units, nu1, nu2, activation_fn)
L521 def get_decoder_dynaernn(node_num, d, n_units, nu1, nu2, activation_fn)
L544 def get_autoencoder(encoder, decoder)
L556 def get_lstm_encoder(n_nodes, look_back, d, n_units, activation_fn, bias_reg, input_reg, recurr_reg, ret_seq=True)
L596 def get_lstm_decoder(n_nodes, look_back, d, n_units, activation_fn, nu1, nu2, bias_reg, input_reg, recurr_reg)
L634 def get_lstm_encoder_v2(n_nodes, look_back, d, n_units, activation_fn, nu1, nu2, bias_reg, input_reg, recurr_reg, ret_seq=True)
L672 def get_lstm_decoder_v2(n_nodes, look_back, d, n_units, activation_fn, nu1, nu2, bias_reg, input_reg, recurr_reg)
L712 def get_lstm_encoder_v3(n_nodes, look_back, d, n_units, activation_fn, nu1, nu2, bias_reg, input_reg, recurr_reg, ret_seq=True)
L763 def get_lstm_decoder_v3(n_nodes, look_back, d, n_units, activation_fn, nu1, nu2, bias_reg, input_reg, recurr_reg)
L803 def get_lstm_autoencoder_v2(encoder, decoder, d)
L849 def get_lstm_autoencoder(encoder, decoder)
L861 def get_aelstm_autoencoder(ae_encoders, lstm_encoder, ae_decoder)
L889 def graphify(reconstruction)
L898 def loadmodel(filename)
L907 def loadweights(model, filename)
L915 def savemodel(model, filename)
L920 def saveweights(model, filename)
```

### dynamicgem/embedding/dynAE.py

- Imports: argparse, dnn_utils, dynamic_graph_embedding, dynamicgem.evaluation, dynamicgem.graph_generation, dynamicgem.utils, dynamicgem.visualization, joblib, keras, keras.callbacks, keras.layers, keras.models, keras.optimizers, keras.regularizers, matplotlib, matplotlib.pyplot, operator, os, sys, tensorflow, time

```text
L35 class DynAE(DynamicGraphEmbedding)
L37 def __init__(self, d, *hyper_dict, **kwargs)
L72 def get_method_name(self)
L75 def get_method_summary(self)
L78 def learn_embeddings(self, graphs)
L116 def weighted_mse_x(y_true, y_pred)
L185 def get_embeddings(self)
L188 def get_edge_weight(self, i, j, embed=None, filesuffix=None)
L200 def get_reconstructed_adj(self, embed=None, node_l=None, filesuffix=None)
L209 def get_reconst_from_embed(self, embed, filesuffix=None)
L227 def predict_next_adj(self, node_l=None)
```

### dynamicgem/embedding/dynAERNN.py

- Imports: argparse, dnn_utils, dynamic_graph_embedding, dynamicgem.evaluation, dynamicgem.graph_generation, dynamicgem.utils, dynamicgem.visualization, joblib, keras, keras.callbacks, keras.layers, keras.models, keras.optimizers, matplotlib, matplotlib.pyplot, operator, os, sys, tensorflow, time

```text
L30 class DynAERNN(DynamicGraphEmbedding)
L32 def __init__(self, d, *hyper_dict, **kwargs)
L67 def get_method_name(self)
L70 def get_method_summary(self)
L73 def learn_embeddings(self, graphs)
L147 def weighted_mse_x(y_true, y_pred)
L221 def get_embeddings(self)
L224 def get_edge_weight(self, i, j, embed=None, filesuffix=None)
L236 def get_reconstructed_adj(self, embed=None, node_l=None, filesuffix=None)
L245 def get_reconst_from_embed(self, embed, filesuffix=None)
L263 def predict_next_adj(self, node_l=None)
```

### dynamicgem/embedding/dynamic_graph_embedding.py

- Imports: abc

```text
L4 class DynamicGraphEmbedding()
L7 def __init__(self, d)
L15 def get_method_name(self)
L23 def get_method_summary(self)
L31 def learn_embeddings(self, graphs)
L39 def get_embeddings(self)
L47 def get_edge_weight(self, i, j)
L58 def get_edge_weight_at_t(self, i, j, t)
L70 def get_reconstructed_adjs(self)
L78 def predict_next_embedding(self)
L86 def predict_next_graph_adj(self)
```

### dynamicgem/embedding/dynamicTriad.py

- Imports: __future__, argparse, dynamicgem.dynamictriad.core, dynamicgem.dynamictriad.core.algorithm.embutils, dynamicgem.dynamictriad.core.dataset.dataset_utils, dynamicgem.evaluation, dynamicgem.graph_generation, dynamicgem.utils, importlib, keras, matplotlib, matplotlib.pyplot, networkx, operator, os, os.path, pdb, random, sdne_utils, six.moves, sklearn, sklearn.cross_validation, sklearn.linear_model, sklearn.metrics, sklearn.model_selection, static_graph_embedding, sys, tensorflow, time

```text
L45 class dynamicTriad(StaticGraphEmbedding)
L74 def __init__(self, d, *hyper_dict, **kwargs)
L93 def __make_classifier(self)
L103 def load_trainmod(self, modname)
L107 def load_datamod(self, modname)
L111 def load_or_update_cache(self, ds, cachefn)
L131 def export(self, vertices, data, outdir)
L147 def load_embedding(self, fn, vs)
L159 def get_method_name(self)
L162 def get_method_summary(self)
L165 def learn_embedding(self)
L275 def get_embedding(self)
L280 def get_edge_weight(self, t, i, j)
L293 def get_reconstructed_adj(self, t, X=None, node_l=None)
L307 def sample_link_reconstruction(self, g, sample_nodes=None, negdup=1)
L351 class ResultPresenter(object)
L352 def __init__(self)
L355 def add_result(self, res)
L361 def show_result(self)
L367 def __classify(self, feat, lbs)
L402 def link_predict(self, g, t, intv=0, repeat=1)
L422 def predict_next_adj(self, t, node_l=None)
L428 def plotresults(self, dynamic_sbm_series)
```

### dynamicgem/embedding/dynRNN.py

- Imports: argparse, dnn_utils, dynamic_graph_embedding, dynamicgem.evaluation, dynamicgem.graph_generation, dynamicgem.utils, dynamicgem.visualization, joblib, keras, keras.layers, keras.models, keras.optimizers, matplotlib, matplotlib.pyplot, operator, os, pdb, sys, time

```text
L31 class DynRNN(DynamicGraphEmbedding)
L33 def __init__(self, d, *hyper_dict, **kwargs)
L68 def get_method_name(self)
L71 def get_method_summary(self)
L74 def learn_embeddings(self, graphs)
L150 def weighted_mse_x(y_true, y_pred)
L220 def get_embeddings(self)
L223 def get_edge_weight(self, i, j, embed=None, filesuffix=None)
L235 def get_reconstructed_adj(self, embed=None, node_l=None, filesuffix=None)
L244 def get_reconst_from_embed(self, embed, filesuffix=None)
L265 def predict_next_adj(self, node_l=None)
```

### dynamicgem/embedding/dynSDNE.py

- Imports: dynamicgem.evaluation, dynamicgem.evaluation.dynamic_graph_embedding, dynamicgem.graph_generation, dynamicgem.utils, keras, keras.layers, keras.models, keras.optimizers, keras.regularizers, matplotlib, matplotlib.pyplot, networkx, numpy, os, scipy.io, sdne_utils, sys, tensorflow, time

```text
L35 class DynSDNE(DynamicGraphEmbedding)
L37 def __init__(self, *hyper_dict, **kwargs)
L72 def get_method_name(self)
L75 def get_method_summary(self)
L78 def learn_embedding(self, graph=None, edge_f=None, is_weighted=False, no_python=False)
L143 def weighted_mse_x(y_true, y_pred)
L153 def weighted_mse_y(y_true, y_pred)
L212 def get_embedding(self, filesuffix=None)
L217 def get_edge_weight(self, i, j, embed=None, filesuffix=None)
L229 def get_reconstructed_adj(self, embed=None, node_l=None, filesuffix=None)
L238 def get_reconst_from_embed(self, embed, node_l=None, filesuffix=None)
```

### dynamicgem/embedding/graphFac_dynamic.py

- Imports: dynamic_graph_embedding, dynamicgem.graph_generation, dynamicgem.utils, dynamicgem.visualization, matplotlib, matplotlib.pyplot, networkx, numpy, os, pdb, scipy.io, sys

```text
L26 class GraphFactorization(DynamicGraphEmbedding)
L28 def __init__(self, d, n_iter, n_iter_sub, eta, regu, kappa, initEmbed=None)
L48 def get_method_name(self)
L51 def get_method_summary(self)
L54 def getFVal(self, adj_mtx, X, prev_step_emb=None)
L64 def learn_embedding(self, graph, prevEmbed=None)
L106 def learn_embeddings(self, graphs, prevStepInfo=False)
L133 def get_embedding(self)
L136 def get_embeddings(self)
L139 def get_edge_weight(self, i, j)
L142 def get_reconstructed_adj(self, X=None)
```

### dynamicgem/embedding/sdne_dynamic.py

- Imports: argparse, dynamic_graph_embedding, dynamicgem.graph_generation, dynamicgem.utils, dynamicgem.visualization, keras, keras.layers, keras.models, keras.optimizers, keras.regularizers, matplotlib, matplotlib.pyplot, numpy, os, pdb, scipy.io, sdne_utils, sys, theano.printing, time

```text
L34 class SDNE(DynamicGraphEmbedding)
L36 def __init__(self, d, beta, alpha, nu1, nu2, K, n_units, rho, n_iter, n_iter_subs, xeta, n_batch, modelfile=None, weightfile=None, node_frac=1, n_walks_per_node=5, len_rw=2)
L89 def get_method_name(self)
L92 def get_method_summary(self)
L95 def learn_embedding(self, graph, prevStepInfo=True, loadfilesuffix=None, savefilesuffix=None, subsample=False)
L227 def weighted_mse_x(y_true, y_pred)
L233 def weighted_mse_y(y_true, y_pred)
L298 def learn_embeddings(self, graphs, prevStepInfo=False, loadsuffixinfo=None, savesuffixinfo=None, subsample=False)
L325 def get_embedding(self, filesuffix)
L328 def get_embeddings(self)
L331 def get_edge_weight(self, i, j, embed=None, filesuffix=None)
L343 def get_reconstructed_adj(self, embed=None, filesuffix=None)
L352 def get_reconst_from_embed(self, embed, filesuffix=None)
```

### dynamicgem/embedding/sdne_utils.py

- Imports: keras.layers, keras.models, keras.regularizers, numpy, pdb

```text
L8 def model_batch_predictor(model, X, batch_size)
L31 def model_batch_predictor_v2(model, X, batch_size)
L62 def batch_generator_ae(X, beta, batch_size, shuffle)
L122 def batch_generator_sdne(X, beta, batch_size, shuffle)
L154 def get_encoder(node_num, d, n_units, nu1, nu2, activation_fn)
L171 def get_decoder(node_num, d, n_units, nu1, nu2, activation_fn)
L193 def get_autoencoder(encoder, decoder)
L205 def graphify(reconstruction)
L215 def loadmodel(filename)
L224 def loadweights(model, filename)
L232 def savemodel(model, filename)
L237 def saveweights(model, filename)
```

### dynamicgem/embedding/static_graph_embedding.py

- Imports: abc

```text
L4 class StaticGraphEmbedding()
L7 def __init__(self, d)
L14 def get_method_name(self)
L21 def get_method_summary(self)
L28 def learn_embedding(self, graph)
L35 def get_embedding(self)
L42 def get_edge_weight(self, i, j)
L51 def get_reconstructed_adj(self)
```

### dynamicgem/embedding/TIMERS.py

- Imports: TIMERS_ALL, argparse, dynamicgem.embedding.sdne_utils, dynamicgem.embedding.static_graph_embedding, dynamicgem.evaluation, dynamicgem.graph_generation, dynamicgem.utils, matplotlib, matplotlib.pyplot, networkx, numpy, operator, os, pdb, scipy.io, sys, time

```text
L36 class TIMERS(StaticGraphEmbedding)
L48 def __init__(self, *hyper_dict, **kwargs)
L64 def get_method_name(self)
L67 def get_method_summary(self)
L70 def learn_embedding(self, graph=None)
L74 def plotresults(self, dynamic_sbm_series)
L92 def get_embedding(self, outdir_tmp, method)
L98 def get_edge_weight(self, t, i, j)
L105 def get_reconstructed_adj(self, t, X=None, node_l=None)
L119 def predict_next_adj(self, t, node_l=None)
```

### dynamicgem/evaluation/__init__.py


### dynamicgem/evaluation/evaluate_graph_reconstruction.py

- Imports: cPickle, dynamicgem.utils, metrics, networkx, numpy, pickle

```text
L9 def evaluateStaticGraphReconstruction(digraph, graph_embedding, X_stat, node_l=None, sample_ratio_e=None, file_suffix=None, is_undirected=True, is_weighted=False)
L55 def expGR(digraph, graph_embedding, X, n_sampled_nodes, rounds, res_pre, m_summ, file_suffix=None, is_undirected=True, sampling_scheme='rw')
```

### dynamicgem/evaluation/evaluate_link_prediction.py

- Imports: cPickle, dynamicgem.evaluation.metrics, dynamicgem.utils, networkx, numpy, pdb, pickle, sys

```text
L17 def evaluateDynamicLinkPrediction(graph, embedding, rounds, n_sample_nodes=None, no_python=False, is_undirected=True, sampling_scheme='u_rand')
L56 def evaluateDynamicLinkPrediction_TIMERS(graph, embedding, t, rounds, n_sample_nodes=None, no_python=False, is_undirected=True, sampling_scheme='u_rand')
L91 def expLP(graphs, embedding, rounds, res_pre, m_summ, n_sample_nodes=1000, train_ratio_init=0.5, no_python=False, is_undirected=True, sampling_scheme='u_rand')
L140 def exp_changedLP(graphs, embedding, rounds, res_pre, m_summ, n_sample_nodes=1000, train_ratio_init=0.5, no_python=False, is_undirected=True, sampling_scheme='u_rand')
L192 def evaluateDynamic_changed_LinkPrediction(graph, embedding, rounds, edges_add, edges_rm, n_sample_nodes=None, no_python=False, is_undirected=True, sampling_scheme='u_rand')
L230 def evaluateDynamic_changed_LinkPrediction_v2(graph, embedding, rounds, edges_add, edges_rm, n_sample_nodes=None, no_python=False, is_undirected=True, sampling_scheme='u_rand')
L278 def getchangedlinks(G, Gnew)
L297 def expstatic_changedLP(dynamic_sbm_series, graphs, embedding, rounds, res_pre, m_summ, n_sample_nodes=1000, train_ratio_init=0.5, no_python=False, is_undirected=True, sampling_scheme='u_rand')
L350 def expstaticLP(dynamic_sbm_series, graphs, embedding, rounds, res_pre, m_summ, n_sample_nodes=1000, train_ratio_init=0.5, no_python=False, is_undirected=True, sampling_scheme='u_rand')
L401 def expstaticLP_TIMERS(dynamic_sbm_series, graphs, embedding, rounds, res_pre, m_summ, n_sample_nodes=1000, train_ratio_init=0.5, no_python=False, is_undirected=True, sampling_scheme='u_rand')
L452 def expstaticLP_TRIAD(dynamic_sbm_series, graphs, embedding, rounds, res_pre, m_summ, n_sample_nodes=1000, train_ratio_init=0.5, no_python=False, is_undirected=True, sampling_scheme='u_rand')
```

### dynamicgem/evaluation/metrics.py

- Imports: numpy, pdb

```text
L7 def computePrecisionCurve(predicted_edge_list, true_digraph, max_k=-1)
L28 def computeMAP(predicted_edge_list, true_digraph, max_k=-1)
L50 def checkedges(edge_list, e)
L65 def getMetricsHeader()
L71 def getPrecisionReport(prec_curv, edge_num)
L85 def getStabilityDev(X1, X2, S1, S2)
L91 def getEmbeddingShift(X1, X2, S1, S2)
L96 def getNodeAnomaly(X_dyn)
L105 def computePrecisionCurve_changed(predicted_edge_list, true_digraph, node_edges_rm, max_k=-1)
L138 def computeMAP_changed(predicted_edge_list, true_digraph, node_dict, edges_rm, max_k=-1)
```

### dynamicgem/evaluation/standardTest.py

- Imports: __future__, argparse, core, importlib, numpy, os, os.path, random, six.moves, sklearn, sklearn.cross_validation, sklearn.linear_model, sklearn.metrics, sklearn.model_selection, sys

```text
L28 class standardTest(object)
L29 def __init__(self, ds, emb, **kwargs)
L38 def __make_classifier(self)
L48 def __classify(self, feat, lbs)
L79 def __classify_multifeat(self, feat, lbs, decision_func=None)
L82 def decision_func(model, feat)
L126 class ResultPresenter(object)
L127 def __init__(self)
L130 def add_result(self, res)
L136 def show_result(self)
L143 def node_classify(self, ds, emb, scale=None, intv=0, repeat=1)
L166 def all_link_predict(self, ds, emb, intv=0, repeat=1)
L178 def changed_link_predict(self, ds, emb, intv=0, repeat=1)
L189 def run_tests(self, tests, repeat=1)
L234 def load_datamod(modname)
L239 def load_or_update_cache(ds, cacheprefix)
L257 def load_embedding(fn, vs)
```

### dynamicgem/evaluation/visualize_embedding.py

- Imports: dynamicgem.utils, matplotlib, matplotlib.pyplot, networkx, os, seaborn, sklearn.manifold, sys

```text
L34 def plot_embedding2D(node_pos, node_colors=None, di_graph=None)
L63 def expVis(X, res_pre, m_summ, node_labels=None, di_graph=None)
L76 def plot_single_step(node_pos, graph_info, dyn_changed_node)
L102 def plot_static_sbm_embedding(nodes_pos_list, dynamic_sbm_series)
```

### dynamicgem/experiments/exp.py

- Imports: argparse, cPickle, dynamicgem.evaluation.evaluate_graph_reconstruction, dynamicgem.evaluation.evaluate_link_prediction, dynamicgem.graph_generation, dynamicgem.utils, importlib, itertools, json, networkx, numpy, pandas, pdb, pickle, sys, time

```text
L29 def learn_emb(MethObj, graphs, params, res_pre, m_summ)
L59 def run_exps(MethObj, meth, dim, graphs, data_set, params)
L89 def get_max(val, val_max, idx, idx_max)
L96 def choose_best_hyp(data_set, graphs, params)
L182 def call_plot_hyp(data_set, params)
L200 def call_plot_hyp_all(data_sets, params)
L218 def call_exps(params, data_set, n_graphs)
```

### dynamicgem/graph_generation/__init__.py


### dynamicgem/graph_generation/createHepTHCollabNet_nx.py

- Imports: networkx, os, pdb, pickle, re, sys

### dynamicgem/graph_generation/dynamic_military_call_graph.py

- Imports: cPickle, graph_generation, networkx, numpy, pandas, pdb

```text
L66 def _resample_subgraph(call_graph, sampled_edge_indices, subgraph, idx, idx2, startIdx, n_subgraph)
L84 def resample_edges(call_graph, percent_resampled_edges)
L122 def increment_commander_commander_calls(call_graph, inc_factor)
L132 def increment_commander_soldier_calls(call_graph, inc_factor)
L143 def increment_soldier_soldier_calls(call_graph, inc_factor)
L154 def get_dynamic_military_call_graph(percent_resampled_edges, inc_factor, n_peace, n_plan, n_order, n_event)
```

### dynamicgem/graph_generation/dynamic_military_call_graph_v1.py

- Imports: cPickle, networkx, numpy, pandas, pdb, static_military_call_graph

```text
L9 def resample_edge_for_node(call_graph, node_id)
L25 def resample_nodes(call_graph, k)
L32 def resample_edges(call_graph, percent_resampled_edges)
L54 def increment_commander_commander_calls(call_graph, inc_factor)
L63 def increment_commander_soldier_calls(call_graph, inc_factor)
L73 def increment_soldier_soldier_calls(call_graph, inc_factor)
L84 def get_dynamic_military_call_graph(percent_resampled_edges, inc_factor, n_peace, n_plan, n_order, n_event)
```

### dynamicgem/graph_generation/dynamic_SBM_graph.py

- Imports: dynamicgem.graph_generation, dynamicgem.utils, matplotlib.pyplot, networkx, numpy, operator, random, sys

```text
L21 def _resample_egde_for_node(sbm_graph, node_id)
L38 def _resample_egde_for_node_v2(sbm_graph, node_id)
L60 def dyn_node_chng(sbm_graph, node_id)
L82 def dyn_node_chng_v2(sbm_graph, node_id)
L105 def random_node_perturbation(sbm_graph, nodes_to_purturb)
L120 def diminish_community(sbm_graph, community_id, nodes_to_purturb, criteria, criteria_r)
L182 def diminish_community_v2(sbm_graph, community_id, nodes_to_purturb, chngnodes)
L238 def get_random_perturbation_series(node_num, community_num, length, nodes_to_purturb)
L256 def get_community_diminish_series(node_num, community_num, length, community_id, nodes_to_purturb, criteria, criteria_r)
L297 def get_community_diminish_series_v2(node_num, community_num, length, community_id, nodes_to_purturb)
L331 def drawGraph(node_num, community_num)
```

### dynamicgem/graph_generation/getAS_nx.py

- Imports: networkx, numpy, os

### dynamicgem/graph_generation/motivation.py

- Imports: SBM_graph, matplotlib, matplotlib.pyplot, networkx, numpy, operator, random, seaborn, sys, utils

```text
L46 def _resample_egde_for_node(sbm_graph, node_id)
L60 def dyn_node_chng(sbm_graph, node_id)
L83 def dyn_node_chng_v2(sbm_graph, node_id)
L108 def diminish_community_v2(sbm_graph, community_id, nodes_to_purturb, chngnodes)
L199 def get_community_diminish_series_v2(node_num, community_num, length, community_id, nodes_to_purturb)
L244 def drawGraph(node_num, community_num)
```

### dynamicgem/graph_generation/SBM_graph.py

- Imports: dynamicgem.utils, matplotlib.pyplot, networkx, numpy, operator, pickle, random, sys

```text
L12 class SBMGraph(object)
L13 def __init__(self, node_num, community_num, community_id=1, nodes_to_purturb=5, inblock_prob=0.2, crossblock_prob=0.01, community_size=None)
L23 def set_mtx_B(self, inblock_prob=0.1, crossblock_prob=0.01)
L29 def set_mtx_B_v2(self, inblock_prob=0.1, crossblock_prob=0.01)
L36 def sample_node_community(self, community_size=None)
L46 def sample_graph(self)
L59 def sample_graph_v2(self, inblock_prob=0.1)
L91 def sample_graph_v3(self, inblock_prob=0.1)
L152 def sample_graph_motiv(self, inblock_prob=0.1)
```

### dynamicgem/graph_generation/SBM_node_migration.py

- Imports: SBM_graph, matplotlib, matplotlib.pyplot, networkx, numpy, operator, random

```text
L18 def get_node_color(node_community)
L24 def drawGraph(node_num, community_num, central_measure, topK, dc_id)
```

### dynamicgem/graph_generation/static_military_call_graph.py

- Imports: cPickle, graph_generation, networkx, numpy, pdb

```text
L9 class StaticMilitaryGraph(object)
L10 def __init__(self, n_soldiers, n_commanders, n_commander_comms, n_family_mem_per_person, inblock_prob, crossblock_prob, commander_to_soldier_p, to_family_p)
L42 def sample_graph(self)
```

### dynamicgem/graph_generation/static_military_call_graph_v1.py

- Imports: SBM_graph, cPickle, networkx, numpy, pdb

```text
L9 class StaticMilitaryGraph(object)
L10 def __init__(self, n_soldiers, n_commanders, n_commander_comms, n_family_mem_per_person, inblock_prob, crossblock_prob, commander_to_soldier_p, to_family_p)
L39 def sample_graph(self)
```

### dynamicgem/graph_generation/static_military_call_graph_v2.py

- Imports: SBM_graph, cPickle, networkx, numpy, pdb

```text
L9 class StaticMilitaryGraph(object)
L10 def __init__(self, n_soldiers, n_commanders, n_commander_comms, n_family_mem_per_person, inblock_prob, crossblock_prob, commander_to_soldier_p, to_family_p)
L42 def construct_mtx_B_component(self, n_communities, inblock_prob=0.1, crossblock_prob=0.01)
L48 def set_mtx_B(self)
L66 def sample_node_communities(self)
L78 def sample_graph(self)
```

### dynamicgem/graph_generation/testgraphgen.py

- Imports: SBM_graph, matplotlib, matplotlib.pyplot, networkx, numpy, operator, os, random, seaborn, sys, utils

```text
L30 def _resample_egde_for_node(sbm_graph, node_id)
L46 def dyn_node_chng_v2(sbm_graph, node_id)
L70 def diminish_community_v2(sbm_graph, community_id, nodes_to_purturb, chngnodes)
L145 def get_community_diminish_series_v2(node_num, community_num, length, community_id, nodes_to_purturb)
L180 def drawGraph(node_num, community_num)
```

### dynamicgem/graphs/graphstats.py

- Imports: networkx, numpy, os

### dynamicgem/TIMERS/TIMERS_ALL/for_redistribution_files_only/setup.py

- Imports: distutils.command.clean, distutils.command.install, distutils.core

```text
L7 class InstallRuntime(install)
L10 def run(self)
```

### dynamicgem/TIMERS/TIMERS_ALL/for_redistribution_files_only/TIMERS_ALL/__init__.py

- Imports: __future__, atexit, glob, importlib, os, os.path, pdb, platform, re, sys, weakref

```text
L19 class _PathInitializer(object)
L26 def set_interpreter_version(self)
L37 def __init__(self)
L66 def read_path_file(self)
L87 def write_path_file(self)
L115 def get_platform_info(self)
L144 def get_paths_from_os(self)
L211 def update_paths(self)
L224 def import_matlab_pysdk_runtime(self)
L243 def import_matlab(self)
L250 def initialize_package(self)
L256 def initialize_runtime(self, option_list)
L270 def terminate_runtime(self)
L275 def import_cppext(self)
L291 def initialize()
L307 def initialize_runtime(option_list)
L335 def __exit_packages()
```

### dynamicgem/utils/__init__.py


### dynamicgem/utils/dataprep_util.py

- Imports: dynamicgem.graph_generation, matplotlib.pyplot, networkx, numpy, os, sys

```text
L14 def prep_input_dynTriad(graphs, length, dataname)
L47 def prep_input_TIMERS(graphs, length, dataname)
L69 def getemb_dynTriad(dir, length, K)
L88 def getemb_TIMERS(dir, length, K, method)
L142 def get_graph_academic(filepath)
```

### dynamicgem/utils/embed_util.py

- Imports: numpy

```text
L4 def reorient(embed1, embed2)
```

### dynamicgem/utils/evaluation_util.py

- Imports: numpy, random

```text
L5 def getRandomEdgePairs(node_num, sample_ratio=0.01, is_undirected=True)
L20 def getEdgeListFromAdjMtx(adj, threshold=0.0, is_undirected=True, edge_pairs=None)
L39 def splitDiGraphToTrainTest(di_graph, train_ratio, is_undirected=True)
```

### dynamicgem/utils/fig_util.py

- Imports: argparse, cPickle, itertools, matplotlib, matplotlib.pyplot, numpy, os, pandas, pdb, pickle, random, seaborn, six, subprocess

```text
L54 def render_table(data, col_width=2.0, row_height=0.625, font_size=20, header_color='#CD3333', row_colors=['#f1f1f2', 'w'], edge_color='k', bbox=[0, 0, 1, 1], header_columns=1, ax=None, **kwargs)
L80 def render_table2(data, col_width=2.0, row_height=0.625, font_size=20, header_color='#CD3333', row_colors=['#f1f1f2', 'w'], edge_color='k', bbox=[0, 0, 1, 1], header_columns=1, ax=None, **kwargs)
L109 def main()
```

### dynamicgem/utils/graph_util.py

- Imports: cPickle, itertools, networkx, numpy, pdb, pickle, random, time

```text
L11 def transform_DiGraph_to_adj(di_graph)
L19 def transform_adj_to_DiGraph(adj)
L31 def get_lcc(di_graph)
L39 def print_graph_stats(G)
L44 def sample_graph(di_graph, n_sampled_nodes=None, node_l=None)
L63 def sample_graph_nodes(di_graph, node_l)
L82 def sample_graph_withnodes(di_graph, n_sampled_nodes)
L101 def sample_graph_rw(di_graph, n_sampled_nodes=None, random_res_p=0.01, verbose=False)
L178 def sample_graph_rw_int(di_graph, n_sampled_nodes=None, random_res_p=0.01, verbose=False)
L210 def randwalk_DiGraph_to_adj(di_graph, node_frac=0.1, n_walks_per_node=5, len_rw=2)
L244 def addChaos(di_graphs, k)
L255 def addNodeAnomalies(di_graphs, p, k)
L278 def saveGraphToEdgeListTxt(graph, file_name)
L286 def saveGraphToEdgeListTxtn2v(graph, file_name)
L292 def loadGraphFromEdgeListTxt(file_name, directed=True)
L310 def loadEmbedding(file_name)
L321 def loadSBMGraph(file_prefix)
L330 def loadRealGraphSeries(file_prefix, startId, endId)
L338 def saveRealGraphSeries(G, file_prefix='graphs/day_')
L345 def loadDynamicSBmGraph(file_perfix, length)
L362 def saveDynamicSBmGraph(file_perfix, dynamic_graphs)
```

### dynamicgem/utils/plot_util.py

- Imports: argparse, cPickle, itertools, matplotlib, matplotlib.pyplot, numpy, os, pandas, pdb, pickle, random, seaborn

```text
L46 def get_node_color(node_community)
L52 def plot(x_s, y_s, fig_n, x_lab, y_lab, file_save_path, title, legendLabels=None, show=False)
L80 def plot_ts(ts_df, plot_title, eventDates, eventLabels=None, save_file_name=None, xLabel=None, yLabel=None, show=False)
L107 def turn_latex(key_str)
L114 def plot_hyp_data2(hyp_keys, exp_param, meths, data, s_sch='u_rand', dim=2)
L274 def plot_hyp_data(hyp_keys, exp_param, meths, data, s_sch='u_rand', dim=2)
L362 def plot_hyp(hyp_keys, exp_param, meth, data, s_sch='u_rand')
L415 def plot_hyp_all(hyp_keys, exp_param, meth, data_sets, s_sch='u_rand')
L501 def plot_p_at_k(res_pre, res_suffix, exp_type, m_names_f, m_names, d_arr, n_rounds, save_fig_name, T_pred, length, testData, nm, epochs, K=27089, plot_d=False, s_sch='u_rand')
L662 def plot_F1(res_pre, res_suffix, exp_type, m_names_f, m_names, d_arr, n_rounds, save_fig_name, K=1024, plot_d=False)
L761 def plotExpRes(res_pre, methods, exp, d_arr, save_fig_pre, n_rounds, plot_d, T_pred, length, testData, nm=None, epochs=None, samp_scheme='u_rand', K=1000)
```

### dynamicgem/utils/ts_utils.py

- Imports: keras, keras.callbacks, keras.layers, keras.models, keras.optimizers, numpy, pandas, time

```text
L11 def construct_rnn_model(look_back, d, n_units=[20, 20], dense_units=[50, 10], filters=64, kernel_size=5, pool_size=4, method='sgru', bias_reg=None, input_reg=None, recurr_reg=None)
L119 def create_training_samples(graphs, look_back=5, d=2)
L133 def learn_rnn_parameters(ts, ts_exogs, options, look_ahead=1, train_start_date=None, train_end_date=None, test_start_date=None, save_plots=False, method='gru')
```

### dynamicgem/visualization/__init__.py


### dynamicgem/visualization/plot_dynamic_embedding.py

- Imports: matplotlib, matplotlib.pyplot, networkx, numpy, os, pdb, sklearn.manifold, sys, utils

```text
L23 def plot_single_step(node_pos, graph, node_labels)
L40 def plot_dynamic_embedding(nodes_pos_list, graph_series, t_steps, node_labels=None)
```

### dynamicgem/visualization/plot_dynamic_sbm_embedding.py

- Imports: dynamicgem.graph_generation, dynamicgem.utils, matplotlib, matplotlib.pyplot, networkx, numpy, os, pdb, plot_static_embedding, seaborn, sklearn.manifold, sys

```text
L40 def plot_single_step(node_pos, graph_info, graph_info_next, changed_node)
L81 def plot_single_step_v2(node_pos, graph_info, graph_info_next, purturbed_nodes, dyn_changed_node)
L131 def plot_dynamic_sbm_embedding(nodes_pos_list, dynamic_sbm_series)
L155 def plot_dynamic_sbm_embedding_v2(nodes_pos_list, dynamic_sbm_series)
```

### dynamicgem/visualization/plot_static_embedding.py

- Imports: matplotlib.pyplot, networkx, sklearn.manifold

```text
L6 def plot_static_embedding2D(node_pos, node_colors=None, di_graph=None)
```

### example/example.py

- Imports: dynamicgem.embedding.TIMERS, dynamicgem.embedding.ae_static, dynamicgem.embedding.dynAE, dynamicgem.embedding.dynAERNN, dynamicgem.embedding.dynRNN, dynamicgem.embedding.dynamicTriad, dynamicgem.evaluation, dynamicgem.graph_generation, dynamicgem.utils, dynamicgem.visualization, matplotlib.pyplot, networkx, numpy, os, pickle, time

### example/test_ae_static.py

- Imports: dynamicgem.embedding.ae_static, dynamicgem.evaluation, dynamicgem.graph_generation, os, time

```text
L7 def main()
```

### example/test_dynAE.py

- Imports: dynamicgem.embedding.dynAE, dynamicgem.graph_generation, dynamicgem.visualization, matplotlib.pyplot, os, time

```text
L9 def main()
```

### example/test_dynAERNN.py

- Imports: dynamicgem.embedding.dynAERNN, dynamicgem.graph_generation, dynamicgem.visualization, matplotlib.pyplot, os, time

```text
L9 def main()
```

### example/test_dynRNN.py

- Imports: dynamicgem.embedding.dynRNN, dynamicgem.graph_generation, dynamicgem.visualization, matplotlib.pyplot, os, time

```text
L9 def main()
```

### example/test_timers.py

- Imports: dynamicgem.embedding.TIMERS, dynamicgem.graph_generation, dynamicgem.utils, os, time

```text
L8 def main()
```

### setup.py

- Imports: distutils.command.clean, distutils.command.install, distutils.core, glob, imp, os, setuptools, subprocess

```text
L12 class InstallRuntime(install)
L15 def run(self)
L54 def get_package_data(topdir, excluded=set())
L64 def get_data_files(dest, source)
L74 def git_version()
L79 def _minimal_ext_cmd(cmd)
L101 def write_version_py(filename='dynamicgem/version.py')
L137 def setup_package()
L168 def timer_setup()
```
