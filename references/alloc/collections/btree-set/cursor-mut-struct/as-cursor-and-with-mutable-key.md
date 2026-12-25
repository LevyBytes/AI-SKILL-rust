# `std::collections::btree_set::CursorMut`: changing the cursor type with `as_cursor` and `with_mutable_key`

## `as_cursor`

```rust
pub fn as_cursor(&self) -> Cursor<'_, T>
```

`impl<'a, T, A> CursorMut<'a, T, A>`. Nightly-only: `btree_cursors`.

Returns a read-only cursor pointing to the same location as the
`CursorMut`.

[Lifetime of the returned `Cursor`, which freezes the `CursorMut`](../../linked-list/cursor-mut-struct/as-cursor-and-as-list.md#as_cursor).

## `with_mutable_key`

```rust
pub unsafe fn with_mutable_key(self) -> CursorMutKey<'a, T, A>
```

`impl<'a, T, A> CursorMut<'a, T, A>`. Nightly-only: `btree_cursors`.

Converts the cursor into a [`CursorMutKey`](../cursor-mut-key-struct/cursor-mut-key-struct.md), which allows mutating
elements in the tree.

### Safety

Since this cursor allows mutating elements, you must ensure that the
`BTreeSet` invariants are maintained. Specifically:

* The newly inserted element must be unique in the tree.
* All elements in the tree must remain in sorted order.

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set.rs#L2292).
