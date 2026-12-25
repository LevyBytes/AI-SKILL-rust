# `VecDeque`: releasing capacity with `shrink_to_fit` and `shrink_to`

## `shrink_to_fit`

```rust
pub fn shrink_to_fit(&mut self)
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.5.0.

Shrinks the capacity of the deque as much as possible.

It will drop down as close as possible to the length but the allocator may still inform the
deque that there is space for a few more elements.

### Examples

```rust
use std::collections::VecDeque;

let mut buf = VecDeque::with_capacity(15);
buf.extend(0..4);
assert_eq!(buf.capacity(), 15);
buf.shrink_to_fit();
assert!(buf.capacity() >= 4);
```

## `shrink_to`

```rust
pub fn shrink_to(&mut self, min_capacity: usize)
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.56.0.

Shrinks the capacity of the deque with a lower bound.

The capacity will remain at least as large as both the length
and the supplied value.

If the current capacity is less than the lower limit, this is a no-op.

### Examples

```rust
use std::collections::VecDeque;

let mut buf = VecDeque::with_capacity(15);
buf.extend(0..4);
assert_eq!(buf.capacity(), 15);
buf.shrink_to(6);
assert!(buf.capacity() >= 6);
buf.shrink_to(0);
assert!(buf.capacity() >= 4);
```

Source: [`vec_deque`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/mod.rs#L1275).
