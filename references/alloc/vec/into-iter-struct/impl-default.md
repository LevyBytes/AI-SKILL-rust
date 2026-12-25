# `IntoIter` implementations of `Default`

```rust
impl<T, A> Default for IntoIter<T, A> where A: Allocator + Default {
    fn default() -> Self;
}
```

Stable since 1.70.0.

Creates an empty `vec::IntoIter`.

```rust
# use std::vec;
let iter: vec::IntoIter<u8> = Default::default();
assert_eq!(iter.len(), 0);
assert_eq!(iter.as_slice(), &[]);
```

Source: [`into_iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/into_iter.rs#L557).
