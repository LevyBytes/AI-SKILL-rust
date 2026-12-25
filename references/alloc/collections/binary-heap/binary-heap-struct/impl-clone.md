# `BinaryHeap`: overwriting with `clone_from`

```rust
impl<T: Clone, A: Allocator + Clone> Clone for BinaryHeap<T, A> {
    fn clone_from(&mut self, source: &Self);
}
```

Stable since 1.0.0.

Overwrites the contents of `self` with a clone of the contents of `source`.

This method is preferred over simply assigning `source.clone()` to `self`,
as it avoids reallocation if possible.

See [`Vec::clone_from()`](../../../vec/vec-struct/construction/impl-clone.md#clone_from) for more details.

Source: [`binary_heap`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/binary_heap/mod.rs#L450).
