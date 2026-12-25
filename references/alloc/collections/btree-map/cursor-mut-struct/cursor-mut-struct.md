# `std::collections::btree_map::CursorMut` struct

`std::collections::btree_map::CursorMut`, also `alloc::collections::btree_map::CursorMut`.

```rust
pub struct CursorMut<'a, K: 'a, V: 'a, A = Global> { /* private fields */ }
```

Nightly-only: `btree_cursors`.

A cursor over a `BTreeMap` with editing operations.

A `Cursor` is like an iterator, except that it can freely seek back-and-forth, and can
safely mutate the map during iteration. This is because the lifetime of its yielded
references is tied to its own lifetime, instead of just the underlying map. This means
cursors cannot yield multiple elements at once.

Cursors always point to a gap between two elements in the map, and can
operate on the two immediately adjacent elements.

A `CursorMut` is created with the [`BTreeMap::lower_bound_mut`](../btree-map-struct/lower-bound-mut.md) and [`BTreeMap::upper_bound_mut`](../btree-map-struct/upper-bound-mut.md)
methods.

## Trait implementations

```rust
impl<K: Debug, V: Debug, A> Debug for CursorMut<'_, K, V, A>
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L3150).
