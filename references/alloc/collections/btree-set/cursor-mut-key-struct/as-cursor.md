# `std::collections::btree_set::CursorMutKey`: `as_cursor`

```rust
pub fn as_cursor(&self) -> Cursor<'_, T>
```

`impl<'a, T, A> CursorMutKey<'a, T, A>`. Nightly-only: `btree_cursors`.

Returns a read-only cursor pointing to the same location as the
`CursorMutKey`.

The lifetime of the returned `Cursor` is bound to that of the
`CursorMutKey`, which means it cannot outlive the `CursorMutKey` and that the
`CursorMutKey` is frozen for the lifetime of the `Cursor`.

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set.rs#L2357).
