# `std::collections::btree_set::CursorMut` struct

`std::collections::btree_set::CursorMut`, also `alloc::collections::btree_set::CursorMut`.

```rust
pub struct CursorMut<'a, K: 'a, A = Global> { /* private fields */ }
```

Nightly-only: `btree_cursors`.

A cursor over a `BTreeSet` with editing operations.

A `Cursor` is like an iterator, except that it can freely seek back-and-forth, and can
safely mutate the set during iteration. This is because the lifetime of its yielded
references is tied to its own lifetime, instead of just the underlying map. This means
cursors cannot yield multiple elements at once.

Cursors always point to a gap between two elements in the set, and can
operate on the two immediately adjacent elements.

A `CursorMut` is created with the [`BTreeSet::lower_bound_mut`](../btree-set-struct/lower-bound-mut.md) and [`BTreeSet::upper_bound_mut`](../btree-set-struct/upper-bound-mut.md)
methods.

## Trait implementations

```rust
impl<K: Debug, A> Debug for CursorMut<'_, K, A>
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set.rs#L2158).
