# `VecDeque`: adding at the back with `push_back` and `push_back_mut`

## `push_back`

```rust
pub fn push_back(&mut self, value: T)
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.0.0.

Appends an element to the back of the deque.

### Examples

```rust
use std::collections::VecDeque;

let mut buf = VecDeque::new();
buf.push_back(1);
buf.push_back(3);
assert_eq!(3, *buf.back().unwrap());
```

## `push_back_mut`

```rust
#[must_use = "if you don't need a reference to the value, use `VecDeque::push_back` instead"]
pub fn push_back_mut(&mut self, value: T) -> &mut T
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.95.0.

Appends an element to the back of the deque, returning a reference to it.

### Examples

```rust
use std::collections::VecDeque;

let mut d = VecDeque::from([1, 2, 3]);
let x = d.push_back_mut(9);
*x += 1;
assert_eq!(d.back(), Some(&10));
```

Source: [`vec_deque`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/mod.rs#L2385).
