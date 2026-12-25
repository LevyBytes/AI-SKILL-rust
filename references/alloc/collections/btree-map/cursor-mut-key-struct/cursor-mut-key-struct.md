# `std::collections::btree_map::CursorMutKey` struct

`std::collections::btree_map::CursorMutKey`, also `alloc::collections::btree_map::CursorMutKey`.

```rust
pub struct CursorMutKey<'a, K: 'a, V: 'a, A = Global> { /* private fields */ }
```

Nightly-only: `btree_cursors`.

A cursor over a `BTreeMap` with editing operations, and which allows
mutating the key of elements.

A `Cursor` is like an iterator, except that it can freely seek back-and-forth, and can
safely mutate the map during iteration. This is because the lifetime of its yielded
references is tied to its own lifetime, instead of just the underlying map. This means
cursors cannot yield multiple elements at once.

Cursors always point to a gap between two elements in the map, and can
operate on the two immediately adjacent elements.

A `CursorMutKey` is created from a [`CursorMut`](../cursor-mut-struct/cursor-mut-struct.md) with the
[`CursorMut::with_mutable_key`](../cursor-mut-struct/as-cursor-and-with-mutable-key.md#with_mutable_key) method.

## Safety

Since this cursor allows mutating keys, you must ensure that the `BTreeMap`
invariants are maintained. Specifically:

* The key of the newly inserted element must be unique in the tree.
* All keys in the tree must remain in sorted order.

## Trait implementations

```rust
impl<K: Debug, V: Debug, A> Debug for CursorMutKey<'_, K, V, A>
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L3188).
