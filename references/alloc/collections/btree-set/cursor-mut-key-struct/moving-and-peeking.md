# `std::collections::btree_set::CursorMutKey`: moving and looking with `next`, `prev`, `peek_next` and `peek_prev`

## `next`

```rust
pub fn next(&mut self) -> Option<&mut T>
```

`impl<'a, T, A> CursorMutKey<'a, T, A>`. Nightly-only: `btree_cursors`.

Advances the cursor to the next gap, returning the  element that it
moved over.

If the cursor is already at the end of the set then `None` is returned
and the cursor is not moved.

## `prev`

```rust
pub fn prev(&mut self) -> Option<&mut T>
```

`impl<'a, T, A> CursorMutKey<'a, T, A>`. Nightly-only: `btree_cursors`.

Advances the cursor to the previous gap, returning the element that it
moved over.

If the cursor is already at the start of the set then `None` is returned
and the cursor is not moved.

## `peek_next`

```rust
pub fn peek_next(&mut self) -> Option<&mut T>
```

`impl<'a, T, A> CursorMutKey<'a, T, A>`. Nightly-only: `btree_cursors`.

Returns a reference to the next element without moving the cursor.

If the cursor is at the end of the set then `None` is returned

## `peek_prev`

```rust
pub fn peek_prev(&mut self) -> Option<&mut T>
```

`impl<'a, T, A> CursorMutKey<'a, T, A>`. Nightly-only: `btree_cursors`.

Returns a reference to the previous element without moving the cursor.

If the cursor is at the start of the set then `None` is returned.

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set.rs#L2320).
