# Shortcomings of the current incremental system

## Shortcomings of the current system

There are many things that still can be improved.

### Incrementality of on-disk data structures

The current system is not able to update on-disk caches and the dependency graph in-place.
Instead, it has to rewrite each file entirely in each compilation session.
The overhead of doing so is a few percent of total compilation time.

### Unnecessary data dependencies

Data structures used as query results could be factored in a way that removes
edges from the dependency graph.
Especially "span" information is very volatile,
so including it in query result will increase the chance that the result won't be reusable.
See <https://github.com/rust-lang/rust/issues/47389> for more information.

Source: [`incremental-compilation-in-detail`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/queries/incremental-compilation-in-detail.md#shortcomings-of-the-current-system).
