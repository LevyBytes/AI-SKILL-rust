# `VecDeque`: adding at the front with `push_front` and `push_front_mut`

## `push_front`

```rust
pub fn push_front(&mut self, value: T)
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.0.0.

Prepends an element to the deque.

### Examples

```rust
use std::collections::VecDeque;

let mut d = VecDeque::new();
d.push_front(1);
d.push_front(2);
assert_eq!(d.front(), Some(&2));
```

## `push_front_mut`

```rust
#[must_use = "if you don't need a reference to the value, use `VecDeque::push_front` instead"]
pub fn push_front_mut(&mut self, value: T) -> &mut T
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.95.0.

Prepends an element to the deque, returning a reference to it.

### Examples

```rust
use std::collections::VecDeque;

let mut d = VecDeque::from([1, 2, 3]);
let x = d.push_front_mut(8);
*x -= 1;
assert_eq!(d.front(), Some(&7));
```

Source: [`vec_deque`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/mod.rs#L2342).
