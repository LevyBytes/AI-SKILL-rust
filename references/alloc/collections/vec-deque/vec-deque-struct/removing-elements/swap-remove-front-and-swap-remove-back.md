# `VecDeque`: constant-time removal with `swap_remove_front` and `swap_remove_back`

## `swap_remove_front`

```rust
pub fn swap_remove_front(&mut self, index: usize) -> Option<T>
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.5.0.

Removes an element from anywhere in the deque and returns it,
replacing it with the first element.

This does not preserve ordering, but is *O*(1).

Returns `None` if `index` is out of bounds.

Element at index 0 is the front of the queue.

### Examples

```rust
use std::collections::VecDeque;

let mut buf = VecDeque::new();
assert_eq!(buf.swap_remove_front(0), None);
buf.push_back(1);
buf.push_back(2);
buf.push_back(3);
assert_eq!(buf, [1, 2, 3]);

assert_eq!(buf.swap_remove_front(2), Some(3));
assert_eq!(buf, [2, 1]);
```

## `swap_remove_back`

```rust
pub fn swap_remove_back(&mut self, index: usize) -> Option<T>
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.5.0.

Removes an element from anywhere in the deque and returns it,
replacing it with the last element.

This does not preserve ordering, but is *O*(1).

Returns `None` if `index` is out of bounds.

Element at index 0 is the front of the queue.

### Examples

```rust
use std::collections::VecDeque;

let mut buf = VecDeque::new();
assert_eq!(buf.swap_remove_back(0), None);
buf.push_back(1);
buf.push_back(2);
buf.push_back(3);
assert_eq!(buf, [1, 2, 3]);

assert_eq!(buf.swap_remove_back(0), Some(1));
assert_eq!(buf, [3, 2]);
```

Source: [`vec_deque`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/mod.rs#L2512).
