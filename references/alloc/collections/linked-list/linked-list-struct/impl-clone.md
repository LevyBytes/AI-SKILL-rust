# `LinkedList`: overwriting with `clone_from`

```rust
impl<T: Clone, A: Allocator + Clone> Clone for LinkedList<T, A> {
    fn clone_from(&mut self, source: &Self);
}
```

Stable since 1.0.0.

Overwrites the contents of `self` with a clone of the contents of `source`.

This method is preferred over simply assigning `source.clone()` to `self`,
as it avoids reallocation of the nodes of the linked list. Additionally,
if the element type `T` overrides `clone_from()`, this will reuse the
resources of `self`'s elements as well.

Source: [`linked_list.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/linked_list.rs#L2208).
