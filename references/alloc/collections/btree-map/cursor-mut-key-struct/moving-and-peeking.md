# `std::collections::btree_map::CursorMutKey`: moving and looking with `next`, `prev`, `peek_next` and `peek_prev`

## `next`

```rust
pub fn next(&mut self) -> Option<(&mut K, &mut V)>
```

`impl<'a, K, V, A> CursorMutKey<'a, K, V, A>`. Nightly-only: `btree_cursors`.

Advances the cursor to the next gap, returning the key and value of the
element that it moved over.

If the cursor is already at the end of the map then `None` is returned
and the cursor is not moved.

## `prev`

```rust
pub fn prev(&mut self) -> Option<(&mut K, &mut V)>
```

`impl<'a, K, V, A> CursorMutKey<'a, K, V, A>`. Nightly-only: `btree_cursors`.

Advances the cursor to the previous gap, returning the key and value of
the element that it moved over.

If the cursor is already at the start of the map then `None` is returned
and the cursor is not moved.

## `peek_next`

```rust
pub fn peek_next(&mut self) -> Option<(&mut K, &mut V)>
```

`impl<'a, K, V, A> CursorMutKey<'a, K, V, A>`. Nightly-only: `btree_cursors`.

Returns a reference to the key and value of the next element without
moving the cursor.

If the cursor is at the end of the map then `None` is returned.

## `peek_prev`

```rust
pub fn peek_prev(&mut self) -> Option<(&mut K, &mut V)>
```

`impl<'a, K, V, A> CursorMutKey<'a, K, V, A>`. Nightly-only: `btree_cursors`.

Returns a reference to the key and value of the previous element
without moving the cursor.

If the cursor is at the start of the map then `None` is returned.

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L3347).
