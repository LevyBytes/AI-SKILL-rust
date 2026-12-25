# `LinkedList`: cursors with `cursor_front`, `cursor_back`, `cursor_front_mut` and `cursor_back_mut`

## `cursor_front`

```rust
#[must_use]
pub fn cursor_front(&self) -> Cursor<'_, T, A>
```

`impl<T, A: Allocator> LinkedList<T, A>`. Nightly-only: `linked_list_cursors`.

Provides a cursor at the front element.

The cursor is pointing to the "ghost" non-element if the list is empty.

## `cursor_front_mut`

```rust
#[must_use]
pub fn cursor_front_mut(&mut self) -> CursorMut<'_, T, A>
```

`impl<T, A: Allocator> LinkedList<T, A>`. Nightly-only: `linked_list_cursors`.

Provides a cursor with editing operations at the front element.

The cursor is pointing to the "ghost" non-element if the list is empty.

## `cursor_back`

```rust
#[must_use]
pub fn cursor_back(&self) -> Cursor<'_, T, A>
```

`impl<T, A: Allocator> LinkedList<T, A>`. Nightly-only: `linked_list_cursors`.

Provides a cursor at the back element.

The cursor is pointing to the "ghost" non-element if the list is empty.

## `cursor_back_mut`

```rust
#[must_use]
pub fn cursor_back_mut(&mut self) -> CursorMut<'_, T, A>
```

`impl<T, A: Allocator> LinkedList<T, A>`. Nightly-only: `linked_list_cursors`.

Provides a cursor with editing operations at the back element.

The cursor is pointing to the "ghost" non-element if the list is empty.

Source: [`linked_list.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/linked_list.rs#L590).
