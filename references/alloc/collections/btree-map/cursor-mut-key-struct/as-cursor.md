# `std::collections::btree_map::CursorMutKey`: `as_cursor`

```rust
pub fn as_cursor(&self) -> Cursor<'_, K, V>
```

`impl<'a, K, V, A> CursorMutKey<'a, K, V, A>`. Nightly-only: `btree_cursors`.

Returns a read-only cursor pointing to the same location as the
`CursorMutKey`.

The lifetime of the returned `Cursor` is bound to that of the
`CursorMutKey`, which means it cannot outlive the `CursorMutKey` and that the
`CursorMutKey` is frozen for the lifetime of the `Cursor`.

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L3424).
