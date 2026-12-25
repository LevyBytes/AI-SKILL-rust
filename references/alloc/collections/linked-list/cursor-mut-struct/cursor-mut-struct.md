# `std::collections::linked_list::CursorMut` struct

`std::collections::linked_list::CursorMut`, also `alloc::collections::linked_list::CursorMut`.

```rust
pub struct CursorMut<'a, T: 'a, A: Allocator = Global> { /* private fields */ }
```

Nightly-only: `linked_list_cursors`.

A cursor over a `LinkedList` with editing operations.

A `Cursor` is like an iterator, except that it can freely seek back-and-forth, and can
safely mutate the list during iteration. This is because the lifetime of its yielded
references is tied to its own lifetime, instead of just the underlying list. This means
cursors cannot yield multiple elements at once.

Cursors always rest between two elements in the list, and index in a logically circular way.
To accommodate this, there is a "ghost" non-element that yields `None` between the head and
tail of the list.

## Trait implementations

```rust
impl<T: Debug, A: Allocator> Debug for CursorMut<'_, T, A>
impl<T: Send, A: Allocator + Send> Send for CursorMut<'_, T, A>
impl<T: Sync, A: Allocator + Sync> Sync for CursorMut<'_, T, A>
```

Source: [`linked_list.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/linked_list.rs#L1401).
