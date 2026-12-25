# `LinkedList`: adding at the front with `push_front` and `push_front_mut`

## `push_front`

```rust
pub fn push_front(&mut self, elt: T)
```

`impl<T, A: Allocator> LinkedList<T, A>`. Stable since 1.0.0.

Adds an element to the front of the list.

This operation should compute in *O*(1) time.

### Examples

```rust
use std::collections::LinkedList;

let mut dl = LinkedList::new();

dl.push_front(2);
assert_eq!(dl.front().unwrap(), &2);

dl.push_front(1);
assert_eq!(dl.front().unwrap(), &1);
```

## `push_front_mut`

```rust
#[must_use = "if you don't need a reference to the value, use `LinkedList::push_front` instead"]
pub fn push_front_mut(&mut self, elt: T) -> &mut T
```

`impl<T, A: Allocator> LinkedList<T, A>`. Stable since 1.95.0.

Adds an element to the front of the list, returning a reference to it.

This operation should compute in *O*(1) time.

### Examples

```rust
use std::collections::LinkedList;

let mut dl = LinkedList::from([1, 2, 3]);

let ptr = dl.push_front_mut(2);
*ptr += 4;
assert_eq!(dl.front().unwrap(), &6);
```

Source: [`linked_list.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/linked_list.rs#L861).
