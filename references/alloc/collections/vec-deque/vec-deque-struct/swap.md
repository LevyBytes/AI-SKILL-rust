# `VecDeque`: `swap`

```rust
pub fn swap(&mut self, i: usize, j: usize)
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.0.0.

Swaps elements at indices `i` and `j`.

`i` and `j` may be equal.

Element at index 0 is the front of the queue.

## Panics

Panics if either index is out of bounds.

## Examples

```rust
use std::collections::VecDeque;

let mut buf = VecDeque::new();
buf.push_back(3);
buf.push_back(4);
buf.push_back(5);
assert_eq!(buf, [3, 4, 5]);
buf.swap(0, 2);
assert_eq!(buf, [5, 4, 3]);
```

Source: [`vec_deque`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/mod.rs#L1061).
