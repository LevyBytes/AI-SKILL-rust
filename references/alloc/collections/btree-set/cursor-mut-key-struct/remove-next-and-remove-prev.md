# `std::collections::btree_set::CursorMutKey`: removing neighbors with `remove_next` and `remove_prev`

## `remove_next`

```rust
pub fn remove_next(&mut self) -> Option<T>
```

`impl<'a, T: Ord, A: AllocatorClone> CursorMutKey<'a, T, A>`. Nightly-only: `btree_cursors`.

Removes the next element from the `BTreeSet`.

The element that was removed is returned. The cursor position is
unchanged (before the removed element).

## `remove_prev`

```rust
pub fn remove_prev(&mut self) -> Option<T>
```

`impl<'a, T: Ord, A: AllocatorClone> CursorMutKey<'a, T, A>`. Nightly-only: `btree_cursors`.

Removes the preceding element from the `BTreeSet`.

The element that was removed is returned. The cursor position is
unchanged (after the removed element).

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set.rs#L2524).
