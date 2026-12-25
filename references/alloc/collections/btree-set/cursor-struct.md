# `std::collections::btree_set::Cursor` struct

```rust
pub struct Cursor<'a, K: 'a> { /* private fields */ }
```

`std::collections::btree_set::Cursor`, also `alloc::collections::btree_set::Cursor`. Nightly-only: `btree_cursors`.

A cursor over a `BTreeSet`.

A `Cursor` is like an iterator, except that it can freely seek back-and-forth.

Cursors always point to a gap between two elements in the set, and can
operate on the two immediately adjacent elements.

A `Cursor` is created with the [`BTreeSet::lower_bound`](btree-set-struct/lower-bound.md) and [`BTreeSet::upper_bound`](btree-set-struct/upper-bound.md) methods.

## `next`

```rust
pub fn next(&mut self) -> Option<&'a K>
```

`impl<'a, K> Cursor<'a, K>`. Nightly-only: `btree_cursors`.

Advances the cursor to the next gap, returning the element that it
moved over.

If the cursor is already at the end of the set then `None` is returned
and the cursor is not moved.

## `prev`

```rust
pub fn prev(&mut self) -> Option<&'a K>
```

`impl<'a, K> Cursor<'a, K>`. Nightly-only: `btree_cursors`.

Advances the cursor to the previous gap, returning the element that it
moved over.

If the cursor is already at the start of the set then `None` is returned
and the cursor is not moved.

## `peek_next`

```rust
pub fn peek_next(&self) -> Option<&'a K>
```

`impl<'a, K> Cursor<'a, K>`. Nightly-only: `btree_cursors`.

Returns a reference to next element without moving the cursor.

If the cursor is at the end of the set then `None` is returned

## `peek_prev`

```rust
pub fn peek_prev(&self) -> Option<&'a K>
```

`impl<'a, K> Cursor<'a, K>`. Nightly-only: `btree_cursors`.

Returns a reference to the previous element without moving the cursor.

If the cursor is at the start of the set then `None` is returned.

## Trait implementations

```rust
impl<'a, K: Clone + 'a> Clone for Cursor<'a, K>
impl<K: Debug> Debug for Cursor<'_, K>
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set.rs#L2134).
