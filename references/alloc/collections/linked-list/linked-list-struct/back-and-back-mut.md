# `LinkedList`: the last element with `back` and `back_mut`

## `back`

```rust
#[must_use]
pub fn back(&self) -> Option<&T>
```

`impl<T, A: Allocator> LinkedList<T, A>`. Stable since 1.0.0.

Provides a reference to the back element, or `None` if the list is
empty.

This operation should compute in *O*(1) time.

### Examples

```rust
use std::collections::LinkedList;

let mut dl = LinkedList::new();
assert_eq!(dl.back(), None);

dl.push_back(1);
assert_eq!(dl.back(), Some(&1));
```

## `back_mut`

```rust
pub fn back_mut(&mut self) -> Option<&mut T>
```

`impl<T, A: Allocator> LinkedList<T, A>`. Stable since 1.0.0.

Provides a mutable reference to the back element, or `None` if the list
is empty.

This operation should compute in *O*(1) time.

### Examples

```rust
use std::collections::LinkedList;

let mut dl = LinkedList::new();
assert_eq!(dl.back(), None);

dl.push_back(1);
assert_eq!(dl.back(), Some(&1));

match dl.back_mut() {
    None => {},
    Some(x) => *x = 5,
}
assert_eq!(dl.back(), Some(&5));
```

Source: [`linked_list.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/linked_list.rs#L809).
