# `VecDeque`: reading by index with `get` and `get_mut`

## `get`

```rust
pub fn get(&self, index: usize) -> Option<&T>
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.0.0.

Provides a reference to the element at the given index.

Element at index 0 is the front of the queue.

### Examples

```rust
use std::collections::VecDeque;

let mut buf = VecDeque::new();
buf.push_back(3);
buf.push_back(4);
buf.push_back(5);
buf.push_back(6);
assert_eq!(buf.get(1), Some(&4));
```

## `get_mut`

```rust
pub fn get_mut(&mut self, index: usize) -> Option<&mut T>
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.0.0.

Provides a mutable reference to the element at the given index.

Element at index 0 is the front of the queue.

### Examples

```rust
use std::collections::VecDeque;

let mut buf = VecDeque::new();
buf.push_back(3);
buf.push_back(4);
buf.push_back(5);
buf.push_back(6);
assert_eq!(buf[1], 4);
if let Some(elem) = buf.get_mut(1) {
    *elem = 7;
}
assert_eq!(buf[1], 7);
```

Source: [`vec_deque`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/mod.rs#L996).
