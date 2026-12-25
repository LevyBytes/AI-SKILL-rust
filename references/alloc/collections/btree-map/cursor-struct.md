# `std::collections::btree_map::Cursor` struct

```rust
pub struct Cursor<'a, K: 'a, V: 'a> { /* private fields */ }
```

`std::collections::btree_map::Cursor`, also `alloc::collections::btree_map::Cursor`. Nightly-only: `btree_cursors`.

A cursor over a `BTreeMap`.

A `Cursor` is like an iterator, except that it can freely seek back-and-forth.

Cursors always point to a gap between two elements in the map, and can
operate on the two immediately adjacent elements.

A `Cursor` is created with the [`BTreeMap::lower_bound`](btree-map-struct/lower-bound.md) and [`BTreeMap::upper_bound`](btree-map-struct/upper-bound.md) methods.

## `next`

```rust
pub fn next(&mut self) -> Option<(&'a K, &'a V)>
```

`impl<'a, K, V> Cursor<'a, K, V>`. Nightly-only: `btree_cursors`.

Advances the cursor to the next gap, returning the key and value of the
element that it moved over.

If the cursor is already at the end of the map then `None` is returned
and the cursor is not moved.

## `prev`

```rust
pub fn prev(&mut self) -> Option<(&'a K, &'a V)>
```

`impl<'a, K, V> Cursor<'a, K, V>`. Nightly-only: `btree_cursors`.

Advances the cursor to the previous gap, returning the key and value of
the element that it moved over.

If the cursor is already at the start of the map then `None` is returned
and the cursor is not moved.

## `peek_next`

```rust
pub fn peek_next(&self) -> Option<(&'a K, &'a V)>
```

`impl<'a, K, V> Cursor<'a, K, V>`. Nightly-only: `btree_cursors`.

Returns a reference to the key and value of the next element without
moving the cursor.

If the cursor is at the end of the map then `None` is returned.

## `peek_prev`

```rust
pub fn peek_prev(&self) -> Option<(&'a K, &'a V)>
```

`impl<'a, K, V> Cursor<'a, K, V>`. Nightly-only: `btree_cursors`.

Returns a reference to the key and value of the previous element
without moving the cursor.

If the cursor is at the start of the map then `None` is returned.

## Trait implementations

```rust
impl<K, V> Clone for Cursor<'_, K, V>
impl<K: Debug, V: Debug> Debug for Cursor<'_, K, V>
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L3116).
