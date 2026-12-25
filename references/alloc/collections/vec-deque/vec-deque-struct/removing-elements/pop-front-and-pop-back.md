# `VecDeque`: removing from the ends with `pop_front` and `pop_back`

## `pop_front`

```rust
pub fn pop_front(&mut self) -> Option<T>
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.0.0.

Removes the first element and returns it, or `None` if the deque is
empty.

### Examples

```rust
use std::collections::VecDeque;

let mut d = VecDeque::new();
d.push_back(1);
d.push_back(2);

assert_eq!(d.pop_front(), Some(1));
assert_eq!(d.pop_front(), Some(2));
assert_eq!(d.pop_front(), None);
```

## `pop_back`

```rust
pub fn pop_back(&mut self) -> Option<T>
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.0.0.

Removes the last element from the deque and returns it, or `None` if
it is empty.

### Examples

```rust
use std::collections::VecDeque;

let mut buf = VecDeque::new();
assert_eq!(buf.pop_back(), None);
buf.push_back(1);
buf.push_back(3);
assert_eq!(buf.pop_back(), Some(3));
```

Source: [`vec_deque`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/mod.rs#L2242).
