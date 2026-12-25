# `std::collections::linked_list::CursorMut`: `push_front`, `push_back`, `pop_front` and `pop_back` on the parent list

## `push_front`

```rust
pub fn push_front(&mut self, elt: T)
```

`impl<'a, T, A: Allocator> CursorMut<'a, T, A>`. Nightly-only: `linked_list_cursors`.

Appends an element to the front of the cursor's parent list. The node
that the cursor points to is unchanged, even if it is the "ghost" node.

This operation should compute in *O*(1) time.

## `push_back`

```rust
pub fn push_back(&mut self, elt: T)
```

`impl<'a, T, A: Allocator> CursorMut<'a, T, A>`. Nightly-only: `linked_list_cursors`.

Appends an element to the back of the cursor's parent list. The node
that the cursor points to is unchanged, even if it is the "ghost" node.

This operation should compute in *O*(1) time.

## `pop_front`

```rust
pub fn pop_front(&mut self) -> Option<T>
```

`impl<'a, T, A: Allocator> CursorMut<'a, T, A>`. Nightly-only: `linked_list_cursors`.

Removes the first element from the cursor's parent list and returns it,
or None if the list is empty. The element the cursor points to remains
unchanged, unless it was pointing to the front element. In that case, it
points to the new front element.

This operation should compute in *O*(1) time.

## `pop_back`

```rust
pub fn pop_back(&mut self) -> Option<T>
```

`impl<'a, T, A: Allocator> CursorMut<'a, T, A>`. Nightly-only: `linked_list_cursors`.

Removes the last element from the cursor's parent list and returns it,
or None if the list is empty. The element the cursor points to remains
unchanged, unless it was pointing to the back element. In that case, it
points to the "ghost" element.

This operation should compute in *O*(1) time.

Source: [`linked_list.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/linked_list.rs#L1860).
