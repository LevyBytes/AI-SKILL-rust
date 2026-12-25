# `std::collections::linked_list::Cursor` struct

`std::collections::linked_list::Cursor`, also `alloc::collections::linked_list::Cursor`.

```rust
pub struct Cursor<'a, T: 'a, A: Allocator = Global> { /* private fields */ }
```

Nightly-only: `linked_list_cursors`.

A cursor over a `LinkedList`.

A `Cursor` is like an iterator, except that it can freely seek back-and-forth.

Cursors always rest between two elements in the list, and index in a logically circular way.
To accommodate this, there is a "ghost" non-element that yields `None` between the head and
tail of the list.

When created, cursors start at the front of the list, or the "ghost" non-element if the list is empty.

## Trait implementations

```rust
impl<T, A: Allocator> Clone for Cursor<'_, T, A>
impl<T: Debug, A: Allocator> Debug for Cursor<'_, T, A>
impl<T: Sync, A: Allocator + Sync> Send for Cursor<'_, T, A>
impl<T: Sync, A: Allocator + Sync> Sync for Cursor<'_, T, A>
```

Source: [`linked_list.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/linked_list.rs#L1365).
