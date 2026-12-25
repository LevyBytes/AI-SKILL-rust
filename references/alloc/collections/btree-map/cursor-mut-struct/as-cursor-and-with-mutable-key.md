# `std::collections::btree_map::CursorMut`: changing the cursor type with `as_cursor` and `with_mutable_key`

## `as_cursor`

```rust
pub fn as_cursor(&self) -> Cursor<'_, K, V>
```

`impl<'a, K, V, A> CursorMut<'a, K, V, A>`. Nightly-only: `btree_cursors`.

Returns a read-only cursor pointing to the same location as the
`CursorMut`.

[Lifetime of the returned `Cursor`, which freezes the `CursorMut`](../../linked-list/cursor-mut-struct/as-cursor-and-as-list.md#as_cursor).

## `with_mutable_key`

```rust
pub unsafe fn with_mutable_key(self) -> CursorMutKey<'a, K, V, A>
```

`impl<'a, K, V, A> CursorMut<'a, K, V, A>`. Nightly-only: `btree_cursors`.

Converts the cursor into a [`CursorMutKey`](../cursor-mut-key-struct/cursor-mut-key-struct.md), which allows mutating
the key of elements in the tree.

### Safety

Since this cursor allows mutating keys, you must ensure that the `BTreeMap`
invariants are maintained. Specifically:

* The key of the newly inserted element must be unique in the tree.
* All keys in the tree must remain in sorted order.

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L3320).
