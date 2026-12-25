# `VecDeque`: the first element with `front` and `front_mut`

## `front`

```rust
pub fn front(&self) -> Option<&T>
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.0.0.

Provides a reference to the front element, or `None` if the deque is
empty.

### Examples

```rust
use std::collections::VecDeque;

let mut d = VecDeque::new();
assert_eq!(d.front(), None);

d.push_back(1);
d.push_back(2);
assert_eq!(d.front(), Some(&1));
```

## `front_mut`

```rust
pub fn front_mut(&mut self) -> Option<&mut T>
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.0.0.

Provides a mutable reference to the front element, or `None` if the
deque is empty.

### Examples

```rust
use std::collections::VecDeque;

let mut d = VecDeque::new();
assert_eq!(d.front_mut(), None);

d.push_back(1);
d.push_back(2);
match d.front_mut() {
    Some(x) => *x = 9,
    None => (),
}
assert_eq!(d.front(), Some(&9));
```

Source: [`vec_deque`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/mod.rs#L2152).
