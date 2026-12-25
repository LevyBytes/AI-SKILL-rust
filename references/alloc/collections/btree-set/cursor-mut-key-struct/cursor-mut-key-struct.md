# `std::collections::btree_set::CursorMutKey` struct

`std::collections::btree_set::CursorMutKey`, also `alloc::collections::btree_set::CursorMutKey`.

```rust
pub struct CursorMutKey<'a, K: 'a, A = Global> { /* private fields */ }
```

Nightly-only: `btree_cursors`.

A cursor over a `BTreeSet` with editing operations, and which allows
mutating elements.

A `Cursor` is like an iterator, except that it can freely seek back-and-forth, and can
safely mutate the set during iteration. This is because the lifetime of its yielded
references is tied to its own lifetime, instead of just the underlying set. This means
cursors cannot yield multiple elements at once.

Cursors always point to a gap between two elements in the set, and can
operate on the two immediately adjacent elements.

A `CursorMutKey` is created from a [`CursorMut`](../cursor-mut-struct/cursor-mut-struct.md) with the
[`CursorMut::with_mutable_key`](../cursor-mut-struct/as-cursor-and-with-mutable-key.md#with_mutable_key) method.

## Safety

Since this cursor allows mutating elements, you must ensure that the
`BTreeSet` invariants are maintained. Specifically:

* The newly inserted element must be unique in the tree.
* All elements in the tree must remain in sorted order.

## Trait implementations

```rust
impl<K: Debug, A> Debug for CursorMutKey<'_, K, A>
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set.rs#L2195).
