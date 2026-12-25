# Parallel compilation

- Open when asking what `-Z threads` and `-C codegen-units` make concurrent and what is still serial. [Parallel compilation: front-end, code generation, rustdoc and resources](state-of-parallel-rustc.md).
- Open when compiler state shared between threads needs a type from `rustc_data_structures::sync`. [Data structures for the parallel compiler: `Lock`, `RwLock` and `WorkerLocal`](data-structures.md).
- Open when a loop over items or bodies in the compiler should be spread across threads. [Parallel iterator: `par_iter`, `par_for_each_in` and rayon](parallel-iterator.md).
- Open when two threads ask for the same result at once, or wait on each other in a cycle. [The query system under parallel compilation](query-system.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
