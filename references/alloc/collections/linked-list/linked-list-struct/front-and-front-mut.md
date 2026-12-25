# `LinkedList`: the first element with `front` and `front_mut`

## `front`

```rust
#[must_use]
pub fn front(&self) -> Option<&T>
```

`impl<T, A: Allocator> LinkedList<T, A>`. Stable since 1.0.0.

Provides a reference to the front element, or `None` if the list is
empty.

This operation should compute in *O*(1) time.

### Examples

```rust
use std::collections::LinkedList;

let mut dl = LinkedList::new();
assert_eq!(dl.front(), None);

dl.push_front(1);
assert_eq!(dl.front(), Some(&1));
```

## `front_mut`

```rust
#[must_use]
pub fn front_mut(&mut self) -> Option<&mut T>
```

`impl<T, A: Allocator> LinkedList<T, A>`. Stable since 1.0.0.

Provides a mutable reference to the front element, or `None` if the list
is empty.

This operation should compute in *O*(1) time.

### Examples

```rust
use std::collections::LinkedList;

let mut dl = LinkedList::new();
assert_eq!(dl.front(), None);

dl.push_front(1);
assert_eq!(dl.front(), Some(&1));

match dl.front_mut() {
    None => {},
    Some(x) => *x = 5,
}
assert_eq!(dl.front(), Some(&5));
```

Source: [`linked_list.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/linked_list.rs#L755).
