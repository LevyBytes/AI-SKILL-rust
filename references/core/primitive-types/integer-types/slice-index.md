# `usize`: `SliceIndex`, indexing a slice by position

```rust
impl<T> SliceIndex<[T]> for usize
```

Stable since 1.15.0; const is nightly-only: `const_index`.

The methods `index` and `index_mut` panic if the index is out of bounds.

Source: [`index.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/index.rs#L179).
