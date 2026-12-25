# The query system under parallel compilation

The query model has some properties that make it actually feasible to evaluate
multiple queries in parallel without too much effort:

- All data a query provider can access is via the query context, so
  the query context can take care of synchronizing access.
- Query results are required to be immutable so they can safely be used by
  different threads concurrently.

When a query `foo` is evaluated, the cache table for `foo` is locked.

- If there already is a result, we can clone it, release the lock and
  we are done.
- If there is no cache entry and no other active query invocation computing the
  same result, we mark the key as being "in progress", release the lock and
  start evaluating.
- If there *is* another query invocation for the same key in progress, we
  release the lock, and just block the thread until the other invocation has
  computed the result we are waiting for.
  **Cycle error detection** in the parallel
  compiler requires more complex logic than in single-threaded mode.
  When
  worker threads in parallel queries stop making progress due to interdependence,
  the compiler uses an extra thread *(named deadlock handler)* to detect, remove and
  report the cycle error.

The parallel query feature still has implementation to do, most of which is
related to the previous `Data Structures` and `Parallel Iterators`.
See [this open feature tracking issue](https://github.com/rust-lang/rust/issues/48685).

Source: [`parallel-rustc`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/parallel-rustc.md#query-system).
