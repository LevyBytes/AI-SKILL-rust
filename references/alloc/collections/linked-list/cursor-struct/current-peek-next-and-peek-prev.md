# `std::collections::linked_list::Cursor`: reading elements with `current`, `peek_next` and `peek_prev`

## `current`

```rust
#[must_use]
pub fn current(&self) -> Option<&'a T>
```

`impl<'a, T, A: Allocator> Cursor<'a, T, A>`. Nightly-only: `linked_list_cursors`.

Returns a reference to the element that the cursor is currently
pointing to.

This returns `None` if the cursor is currently pointing to the
"ghost" non-element.

## `peek_next`

```rust
#[must_use]
pub fn peek_next(&self) -> Option<&'a T>
```

`impl<'a, T, A: Allocator> Cursor<'a, T, A>`. Nightly-only: `linked_list_cursors`.

Returns a reference to the next element.

If the cursor is pointing to the "ghost" non-element then this returns
the first element of the `LinkedList`. If it is pointing to the last
element of the `LinkedList` then this returns `None`.

## `peek_prev`

```rust
#[must_use]
pub fn peek_prev(&self) -> Option<&'a T>
```

`impl<'a, T, A: Allocator> Cursor<'a, T, A>`. Nightly-only: `linked_list_cursors`.

Returns a reference to the previous element.

If the cursor is pointing to the "ghost" non-element then this returns
the last element of the `LinkedList`. If it is pointing to the first
element of the `LinkedList` then this returns `None`.

Source: [`linked_list.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/linked_list.rs#L1482).
