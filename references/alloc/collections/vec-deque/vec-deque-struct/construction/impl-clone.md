# `VecDeque`: overwriting with `clone_from`

```rust
impl<T: Clone, A: Allocator + Clone> Clone for VecDeque<T, A> {
    fn clone_from(&mut self, source: &Self);
}
```

Stable since 1.0.0.

Overwrites the contents of `self` with a clone of the contents of `source`.

This method is preferred over simply assigning `source.clone()` to `self`,
as it avoids reallocation if possible.

Source: [`vec_deque`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/mod.rs#L119).
