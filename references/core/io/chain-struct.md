# `std::io::Chain` struct

`std::io::Chain`, also `core::io::Chain`.

```rust
#[non_exhaustive]
pub struct Chain<T, U> { /* private fields */ }
```

Stable since 1.0.0.

Adapter to chain together two readers.

This struct is generally created by calling [`chain`](../../alloc/io/read-trait/chain.md) on a reader.
Please see the documentation of [`chain`](../../alloc/io/read-trait/chain.md) for more details.

## Trait implementations

```rust
impl<T: Debug, U: Debug> Debug for Chain<T, U>
```

Source: [`util.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/util.rs#L334).
