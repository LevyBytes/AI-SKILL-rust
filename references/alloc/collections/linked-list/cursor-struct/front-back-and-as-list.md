# `std::collections::linked_list::Cursor`: the parent list with `front`, `back` and `as_list`

## `front`

```rust
#[must_use]
pub fn front(&self) -> Option<&'a T>
```

`impl<'a, T, A: Allocator> Cursor<'a, T, A>`. Nightly-only: `linked_list_cursors`.

Provides a reference to the front element of the cursor's parent list,
or None if the list is empty.

## `back`

```rust
#[must_use]
pub fn back(&self) -> Option<&'a T>
```

`impl<'a, T, A: Allocator> Cursor<'a, T, A>`. Nightly-only: `linked_list_cursors`.

Provides a reference to the back element of the cursor's parent list,
or None if the list is empty.

## `as_list`

```rust
#[must_use]
pub fn as_list(&self) -> &'a LinkedList<T, A>
```

`impl<'a, T, A: Allocator> Cursor<'a, T, A>`. Nightly-only: `linked_list_cursors`.

Provides a reference to the cursor's parent list.

Source: [`linked_list.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/linked_list.rs#L1528).
