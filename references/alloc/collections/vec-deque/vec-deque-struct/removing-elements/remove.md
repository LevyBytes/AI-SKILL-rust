# `VecDeque`: `remove`

```rust
pub fn remove(&mut self, index: usize) -> Option<T>
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.0.0.

Removes and returns the element at `index` from the deque.
Whichever end is closer to the removal point will be moved to make
room, and all the affected elements will be moved to new positions.
Returns `None` if `index` is out of bounds.

Element at index 0 is the front of the queue.

## Examples

```rust
use std::collections::VecDeque;

let mut buf = VecDeque::new();
buf.push_back('a');
buf.push_back('b');
buf.push_back('c');
assert_eq!(buf, ['a', 'b', 'c']);

assert_eq!(buf.remove(1), Some('b'));
assert_eq!(buf, ['a', 'c']);
```

Source: [`vec_deque`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/mod.rs#L2665).
