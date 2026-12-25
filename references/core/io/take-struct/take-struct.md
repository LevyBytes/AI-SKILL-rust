# `std::io::Take` struct

`std::io::Take`, also `core::io::Take`.

```rust
#[non_exhaustive]
pub struct Take<T> { /* private fields */ }
```

Stable since 1.0.0.

Reader adapter which limits the bytes read from an underlying reader.

This struct is generally created by calling [`take`](../../../alloc/io/read-trait/take.md) on a reader.
Please see the documentation of [`take`](../../../alloc/io/read-trait/take.md) for more details.

## Trait implementations

```rust
impl<T: Debug> Debug for Take<T>
impl<T: Seek> Seek for Take<T>
```

Source: [`util.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/util.rs#L459).
