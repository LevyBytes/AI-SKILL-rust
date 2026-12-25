# `IntoIter`: `allocator`

```rust
pub fn allocator(&self) -> &A
```

`impl<T, A: Allocator> IntoIter<T, A>`. Nightly-only: `allocator_ext`.

Returns a reference to the underlying allocator.

Source: [`into_iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/into_iter.rs#L117).
