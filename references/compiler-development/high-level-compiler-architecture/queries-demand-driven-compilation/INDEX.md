# Queries: demand-driven compilation

- Open when asking how query results are reused between compiler runs, or debugging the dependency graph. [Incremental compilation](incremental-compilation/INDEX.md).
- Open when learning the incremental computation library used by `rust-analyzer` and related to rustc's queries. [Salsa](salsa/INDEX.md).
- Open when calling a method such as `tcx.type_of` and asking what the cache does with its result. [Queries: demand-driven compilation, invoking queries and how they execute](invoking-and-executing-queries.md).
- Open when asking how a query on an item reaches the crate-local or external implementation. [Providers: the functions that compute a query](providers.md).
- Open when a crate's `provide` function must fill a field of the `Providers` struct. [How providers are set up and registered](how-providers-are-set-up.md).
- Open when a query about a dependency is answered from its `.rmeta` through `rustc_metadata`. [How queries interact with external crate metadata](queries-and-external-crate-metadata.md).
- Open when declaring a query's name, key, description and result type in `rustc_middle`. [Adding a new query with `rustc_queries!`](adding-a-new-query.md).
- Open when asking why query providers must be pure and how results form a directed acyclic graph. [The query evaluation model: queries, memoization and input data](query-evaluation-model.md).
- Open when following which queries run, and in what order, while a small crate is type checked. [An example execution trace of some queries](example-execution-trace.md).
- Open when a query calls itself, directly or through others, and compilation aborts. [Cycles between queries and the "cycle error"](cycles.md).
- Open when a `Steal<T>` value, such as MIR, was already stolen or must be read before it is. ["Steal" queries: results that are taken out of the cache](steal-queries.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
