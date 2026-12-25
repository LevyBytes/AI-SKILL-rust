# `LinkedList`: adding at the back with `push_back` and `push_back_mut`

## `push_back`

```rust
pub fn push_back(&mut self, elt: T)
```

`impl<T, A: Allocator> LinkedList<T, A>`. Stable since 1.0.0.

Adds an element to the back of the list.

This operation should compute in *O*(1) time.

### Examples

```rust
use std::collections::LinkedList;

let mut d = LinkedList::new();
d.push_back(1);
d.push_back(3);
assert_eq!(3, *d.back().unwrap());
```

## `push_back_mut`

```rust
#[must_use = "if you don't need a reference to the value, use `LinkedList::push_back` instead"]
pub fn push_back_mut(&mut self, elt: T) -> &mut T
```

`impl<T, A: Allocator> LinkedList<T, A>`. Stable since 1.95.0.

Adds an element to the back of the list, returning a reference to it.

This operation should compute in *O*(1) time.

### Examples

```rust
use std::collections::LinkedList;

let mut dl = LinkedList::from([1, 2, 3]);

let ptr = dl.push_back_mut(2);
*ptr += 4;
assert_eq!(dl.back().unwrap(), &6);
```

Source: [`linked_list.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/linked_list.rs#L932).
