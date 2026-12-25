# `std::collections::linked_list::CursorMut`: cutting the list with `split_after` and `split_before`

## `split_after`

```rust
pub fn split_after(&mut self) -> LinkedList<T, A>
where
    A: AllocatorClone,
```

`impl<'a, T, A: Allocator> CursorMut<'a, T, A>`. Nightly-only: `linked_list_cursors`.

Splits the list into two after the current element. This will return a
new list consisting of everything after the cursor, with the original
list retaining everything before.

If the cursor is pointing at the "ghost" non-element then the entire contents
of the `LinkedList` are moved.

## `split_before`

```rust
pub fn split_before(&mut self) -> LinkedList<T, A>
where
    A: AllocatorClone,
```

`impl<'a, T, A: Allocator> CursorMut<'a, T, A>`. Nightly-only: `linked_list_cursors`.

Splits the list into two before the current element. This will return a
new list consisting of everything before the cursor, with the original
list retaining everything after.

If the cursor is pointing at the "ghost" non-element then the entire contents
of the `LinkedList` are moved.

Source: [`linked_list.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/linked_list.rs#L1823).
