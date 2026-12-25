# `std::collections::btree_map::CursorMutKey`: removing neighbors with `remove_next` and `remove_prev`

## `remove_next`

```rust
pub fn remove_next(&mut self) -> Option<(K, V)>
```

`impl<'a, K: Ord, V, A: AllocatorClone> CursorMutKey<'a, K, V, A>`. Nightly-only: `btree_cursors`.

Removes the next element from the `BTreeMap`.

The element that was removed is returned. The cursor position is
unchanged (before the removed element).

## `remove_prev`

```rust
pub fn remove_prev(&mut self) -> Option<(K, V)>
```

`impl<'a, K: Ord, V, A: AllocatorClone> CursorMutKey<'a, K, V, A>`. Nightly-only: `btree_cursors`.

Removes the preceding element from the `BTreeMap`.

The element that was removed is returned. The cursor position is
unchanged (after the removed element).

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L3587).
