# `IterMut`: `Default` is an empty iterator

```rust
impl<T> Default for IterMut<'_, T> {
    fn default() -> Self;
}
```

Stable since 1.70.0.

Creates an empty slice iterator.

```rust
# use core::slice::IterMut;
let iter: IterMut < '_, u8 > = Default::default();
assert_eq!(iter.len(), 0);
```

Source: [`iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/iter.rs#L369).
