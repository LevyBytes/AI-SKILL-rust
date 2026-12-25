# `std::collections::linked_list::CursorMut`: moving with `move_next` and `move_prev`, and its position with `index`

## `index`

```rust
#[must_use]
pub fn index(&self) -> Option<usize>
```

`impl<'a, T, A: Allocator> CursorMut<'a, T, A>`. Nightly-only: `linked_list_cursors`.

Returns the cursor position index within the `LinkedList`.

This returns `None` if the cursor is currently pointing to the
"ghost" non-element.

## `move_next`

```rust
pub fn move_next(&mut self)
```

`impl<'a, T, A: Allocator> CursorMut<'a, T, A>`. Nightly-only: `linked_list_cursors`.

Moves the cursor to the next element of the `LinkedList`.

If the cursor is pointing to the "ghost" non-element then this will move it to
the first element of the `LinkedList`. If it is pointing to the last
element of the `LinkedList` then this will move it to the "ghost" non-element.

## `move_prev`

```rust
pub fn move_prev(&mut self)
```

`impl<'a, T, A: Allocator> CursorMut<'a, T, A>`. Nightly-only: `linked_list_cursors`.

Moves the cursor to the previous element of the `LinkedList`.

If the cursor is pointing to the "ghost" non-element then this will move it to
the last element of the `LinkedList`. If it is pointing to the first
element of the `LinkedList` then this will move it to the "ghost" non-element.

Source: [`linked_list.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/linked_list.rs#L1557).
