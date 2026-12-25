# Cycles between queries and the "cycle error"

Earlier we stated that query invocations form a DAG.
However, it would be easy to form a cyclic graph by, for example, having a query provider like the
following:

```rust,ignore
fn cyclic_query_provider(tcx, key) -> u32 {
  // Invoke the same query with the same key again
  tcx.cyclic_query(key)
}
```

Since query providers are regular functions, this would behave much as expected:
Evaluation would get stuck in an infinite recursion.
A query like this would not be very useful either.
However, sometimes certain kinds of invalid user input
can result in queries being called in a cyclic way.
The query engine includes a check for cyclic invocations of queries with the same input arguments.
And, because cycles are an irrecoverable error, will abort execution with a
"cycle error" message that tries to be human readable.

At some point the compiler had a notion of "cycle recovery".
That is, one could "try" to execute a query,
and if it ended up causing a cycle, proceed in some other fashion.
However, this was later removed because it is not entirely
clear what the theoretical consequences of this are, especially regarding incremental compilation.

Source: [`query-evaluation-model-in-detail`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/queries/query-evaluation-model-in-detail.md#cycles).
