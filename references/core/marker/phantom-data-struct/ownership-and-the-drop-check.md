# `PhantomData`: ownership and the drop check

## Ownership and the drop check

The exact interaction of `PhantomData` with drop check **may change in the future**.

Currently, adding a field of type `PhantomData<T>` indicates that your type *owns* data of type
`T` in very rare circumstances. This in turn has effects on the Rust compiler's [drop check](../../ops/drop-trait/drop-check.md#drop-check)
analysis. For the exact rules, see the [drop check](../../ops/drop-trait/drop-check.md#drop-check) documentation.

Source: [`marker.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/marker.rs#L811).
