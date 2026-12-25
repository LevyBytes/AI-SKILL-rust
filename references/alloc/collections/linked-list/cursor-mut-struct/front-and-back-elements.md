# `std::collections::linked_list::CursorMut`: `front`, `front_mut`, `back` and `back_mut` of the parent list

## `front`

```rust
#[must_use]
pub fn front(&self) -> Option<&T>
```

`impl<'a, T, A: Allocator> CursorMut<'a, T, A>`. Nightly-only: `linked_list_cursors`.

Provides a reference to the front element of the cursor's parent list,
or None if the list is empty.

## `front_mut`

```rust
#[must_use]
pub fn front_mut(&mut self) -> Option<&mut T>
```

`impl<'a, T, A: Allocator> CursorMut<'a, T, A>`. Nightly-only: `linked_list_cursors`.

Provides a mutable reference to the front element of the cursor's
parent list, or None if the list is empty.

## `back`

```rust
#[must_use]
pub fn back(&self) -> Option<&T>
```

`impl<'a, T, A: Allocator> CursorMut<'a, T, A>`. Nightly-only: `linked_list_cursors`.

Provides a reference to the back element of the cursor's parent list,
or None if the list is empty.

## `back_mut`

```rust
#[must_use]
pub fn back_mut(&mut self) -> Option<&mut T>
```

`impl<'a, T, A: Allocator> CursorMut<'a, T, A>`. Nightly-only: `linked_list_cursors`.

Provides a mutable reference to back element of the cursor's parent
list, or `None` if the list is empty.

### Examples

Building and mutating a list with a cursor, then getting the back element:

```rust
#![feature(linked_list_cursors)]
use std::collections::LinkedList;
let mut dl = LinkedList::new();
dl.push_front(3);
dl.push_front(2);
dl.push_front(1);
let mut cursor = dl.cursor_front_mut();
*cursor.current().unwrap() = 99;
*cursor.back_mut().unwrap() = 0;
let mut contents = dl.into_iter();
assert_eq!(contents.next(), Some(99));
assert_eq!(contents.next(), Some(2));
assert_eq!(contents.next(), Some(0));
assert_eq!(contents.next(), None);
```

Source: [`linked_list.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/linked_list.rs#L1944).
