# `std::slice::SliceIndex` trait and its `Output`

## `std::slice::SliceIndex` trait

```rust
pub unsafe trait SliceIndex<T: ?Sized>
```

`std::slice::SliceIndex`, also `core::slice::SliceIndex`.

Stable since 1.28.0; const is nightly-only: `const_index`.

A helper trait used for indexing operations.

Implementations of this trait have to promise that if the argument
to `get_unchecked(_mut)` is a safe reference, then so is the result.

## `Output`

```rust
type Output: ?Sized
```

Required. Stable since 1.28.0; const is nightly-only: `const_index`.

The output type returned by methods.

Source: [`index.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/index.rs#L124).
