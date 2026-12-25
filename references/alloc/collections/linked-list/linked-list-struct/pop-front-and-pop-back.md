# `LinkedList`: removing from the ends with `pop_front` and `pop_back`

## `pop_front`

```rust
pub fn pop_front(&mut self) -> Option<T>
```

`impl<T, A: Allocator> LinkedList<T, A>`. Stable since 1.0.0.

Removes the first element and returns it, or `None` if the list is
empty.

This operation should compute in *O*(1) time.

### Examples

```rust
use std::collections::LinkedList;

let mut d = LinkedList::new();
assert_eq!(d.pop_front(), None);

d.push_front(1);
d.push_front(3);
assert_eq!(d.pop_front(), Some(3));
assert_eq!(d.pop_front(), Some(1));
assert_eq!(d.pop_front(), None);
```

## `pop_back`

```rust
pub fn pop_back(&mut self) -> Option<T>
```

`impl<T, A: Allocator> LinkedList<T, A>`. Stable since 1.0.0.

Removes the last element from a list and returns it, or `None` if
it is empty.

This operation should compute in *O*(1) time.

### Examples

```rust
use std::collections::LinkedList;

let mut d = LinkedList::new();
assert_eq!(d.pop_back(), None);
d.push_back(1);
d.push_back(3);
assert_eq!(d.pop_back(), Some(3));
```

Source: [`linked_list.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/linked_list.rs#L912).
