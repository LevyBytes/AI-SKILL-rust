# `std::collections::linked_list::CursorMut`: `remove_current` and `remove_current_as_list`

## `remove_current`

```rust
pub fn remove_current(&mut self) -> Option<T>
```

`impl<'a, T, A: Allocator> CursorMut<'a, T, A>`. Nightly-only: `linked_list_cursors`.

Removes the current element from the `LinkedList`.

The element that was removed is returned, and the cursor is
moved to point to the next element in the `LinkedList`.

If the cursor is currently pointing to the "ghost" non-element then no element
is removed and `None` is returned.

## `remove_current_as_list`

```rust
pub fn remove_current_as_list(&mut self) -> Option<LinkedList<T, A>>
where
    A: AllocatorClone,
```

`impl<'a, T, A: Allocator> CursorMut<'a, T, A>`. Nightly-only: `linked_list_cursors`.

Removes the current element from the `LinkedList` without deallocating the list node.

The node that was removed is returned as a new `LinkedList` containing only this node.
The cursor is moved to point to the next element in the current `LinkedList`.

If the cursor is currently pointing to the "ghost" non-element then no element
is removed and `None` is returned.

Source: [`linked_list.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/linked_list.rs#L1775).
