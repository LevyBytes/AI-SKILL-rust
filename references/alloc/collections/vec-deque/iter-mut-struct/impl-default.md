# `std::collections::vec_deque::IterMut` implementations of `Default`

```rust
impl<T> Default for IterMut<'_, T> {
    fn default() -> Self;
}
```

Stable since 1.82.0.

Creates an empty `vec_deque::IterMut`.

```rust
# use std::collections::vec_deque;
let iter: vec_deque::IterMut<'_, u8> = Default::default();
assert_eq!(iter.len(), 0);
```

Source: [`iter_mut.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/iter_mut.rs#L139).
