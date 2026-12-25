# `std::collections::linked_list::CursorMut`: adding with `insert_after`, `insert_before`, `splice_after` and `splice_before`

## `splice_after`

```rust
pub fn splice_after(&mut self, list: LinkedList<T>)
```

`impl<'a, T> CursorMut<'a, T>`. Nightly-only: `linked_list_cursors`.

Inserts the elements from the given `LinkedList` after the current one.

If the cursor is pointing at the "ghost" non-element then the new elements are
inserted at the start of the `LinkedList`.

## `splice_before`

```rust
pub fn splice_before(&mut self, list: LinkedList<T>)
```

`impl<'a, T> CursorMut<'a, T>`. Nightly-only: `linked_list_cursors`.

Inserts the elements from the given `LinkedList` before the current one.

If the cursor is pointing at the "ghost" non-element then the new elements are
inserted at the end of the `LinkedList`.

## `insert_after`

```rust
pub fn insert_after(&mut self, item: T)
```

`impl<'a, T, A: Allocator> CursorMut<'a, T, A>`. Nightly-only: `linked_list_cursors`.

Inserts a new element into the `LinkedList` after the current one.

If the cursor is pointing at the "ghost" non-element then the new element is
inserted at the front of the `LinkedList`.

## `insert_before`

```rust
pub fn insert_before(&mut self, item: T)
```

`impl<'a, T, A: Allocator> CursorMut<'a, T, A>`. Nightly-only: `linked_list_cursors`.

Inserts a new element into the `LinkedList` before the current one.

If the cursor is pointing at the "ghost" non-element then the new element is
inserted at the end of the `LinkedList`.

Source: [`linked_list.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/linked_list.rs#L1685).
