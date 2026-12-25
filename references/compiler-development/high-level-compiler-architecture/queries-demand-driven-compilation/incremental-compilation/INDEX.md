# Incremental compilation

- Open when a first explanation is wanted of how a compiler run decides which saved results still hold. [Incremental compilation: the basic red-green algorithm and its improvements](basic-red-green-algorithm.md).
- Open when asking in which order a query's earlier dependencies are checked before it is reused. [The try-mark-green algorithm and the query DAG](try-mark-green-and-the-query-dag.md).
- Open when asking why comparing only the inputs of a query re-runs too much. [Incremental compilation in detail: a basic algorithm and its false positives](basic-algorithm-false-positives.md).
- Open when reading the steps of `try_mark_green` over a dependency node. [Improving accuracy: the red-green algorithm](red-green-change-tracking.md).
- Open when cached data contains a `DefId` that may name another item in the next run. [Persistence between compilation sessions: `DefPath` and other stable IDs](persistence-and-stable-ids.md).
- Open when a query result type needs stable hashing, or its comparison with the previous session is in question. [Checking query results for changes: `StableHash` and `Fingerprint`s](stable-hash-and-fingerprint.md).
- Open when asking how the previous session's dependency nodes are mapped to the current one. [A tale of two `DepGraph`s: the old and the new](old-and-new-dep-graph.md).
- Open when an intermediate query result would vanish from the on-disk cache because only its dependents were read. [Cache promotion: keeping results that were never loaded](cache-promotion.md).
- Open when asking how object files of a codegen unit are reused although LLVM is no query. [Incremental compilation and the compiler backend](codegen-unit-reuse.md).
- Open when a query reads untracked input, is costly to hash or should be saved between sessions. [Query modifiers: `eval_always`, `no_force`, `no_hash`, `cache_on_disk` and `feedable`](query-modifiers.md).
- Open when a query over the whole crate changes on every edit and dependents should be shielded by small queries. [The projection query pattern](projection-query-pattern.md).
- Open when asking why the whole cache is rewritten each session or why span changes invalidate results. [Shortcomings of the current incremental system](shortcomings-of-the-current-system.md).
- Open when a UI test should assert that changing one item does, or does not, affect a query on another. [Testing the dependency graph: `#[rustc_if_this_changed]`](testing-the-dependency-graph.md).
- Open when an unexpected edge makes a query re-run and its origin must be found. [Debugging the dependency graph: `-Z dump-dep-graph` and `RUST_DEP_GRAPH_FILTER`](debugging-the-dependency-graph.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
