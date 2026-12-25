# `VecDeque`: `clear`

```rust
pub fn clear(&mut self)
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.0.0.

Clears the deque, removing all values.

## Examples

```rust
use std::collections::VecDeque;

let mut deque = VecDeque::new();
deque.push_back(1);
deque.clear();
assert!(deque.is_empty());
```

Source: [`vec_deque`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/mod.rs#L2098).
