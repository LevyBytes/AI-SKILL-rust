# `std::collections::linked_list::CursorMut`: read-only views with `as_cursor` and `as_list`

## `as_cursor`

```rust
#[must_use]
pub fn as_cursor(&self) -> Cursor<'_, T, A>
```

`impl<'a, T, A: Allocator> CursorMut<'a, T, A>`. Nightly-only: `linked_list_cursors`.

Returns a read-only cursor pointing to the current element.

The lifetime of the returned `Cursor` is bound to that of the
`CursorMut`, which means it cannot outlive the `CursorMut` and that the
`CursorMut` is frozen for the lifetime of the `Cursor`.

## `as_list`

```rust
#[must_use]
pub fn as_list(&self) -> &LinkedList<T, A>
```

`impl<'a, T, A: Allocator> CursorMut<'a, T, A>`. Nightly-only: `linked_list_cursors`.

Provides a read-only reference to the cursor's parent list.

The lifetime of the returned reference is bound to that of the
`CursorMut`, which means it cannot outlive the `CursorMut` and that the
`CursorMut` is frozen for the lifetime of the reference.

Source: [`linked_list.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/linked_list.rs#L1660).
