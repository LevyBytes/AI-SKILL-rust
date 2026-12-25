# `HashSet`: `clone_from`

```rust
impl<T, S, A> Clone for HashSet<T, S, A> where T: Clone, S: Clone, A: Allocator + Clone {
    fn clone_from(&mut self, other: &Self);
}
```

Stable since 1.0.0.

Overwrites the contents of `self` with a clone of the contents of `source`.

This method is preferred over simply assigning `source.clone()` to `self`,
as it avoids reallocation if possible.

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/set.rs#L1124).
