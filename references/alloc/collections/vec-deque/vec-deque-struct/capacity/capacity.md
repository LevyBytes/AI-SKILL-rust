# `VecDeque`: `capacity`

```rust
pub fn capacity(&self) -> usize
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.0.0.

Returns the number of elements the deque can hold without
reallocating.

## Examples

```rust
use std::collections::VecDeque;

let buf: VecDeque<i32> = VecDeque::with_capacity(10);
assert!(buf.capacity() >= 10);
```

Source: [`vec_deque`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/mod.rs#L1083).
