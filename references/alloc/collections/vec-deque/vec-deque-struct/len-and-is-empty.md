# `VecDeque`: counting elements with `len` and `is_empty`

## `len`

```rust
pub fn len(&self) -> usize
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.0.0.

Returns the number of elements in the deque.

### Examples

```rust
use std::collections::VecDeque;

let mut deque = VecDeque::new();
assert_eq!(deque.len(), 0);
deque.push_back(1);
assert_eq!(deque.len(), 1);
```

## `is_empty`

```rust
pub fn is_empty(&self) -> bool
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.0.0.

Returns `true` if the deque is empty.

### Examples

```rust
use std::collections::VecDeque;

let mut deque = VecDeque::new();
assert!(deque.is_empty());
deque.push_front(1);
assert!(!deque.is_empty());
```

Source: [`vec_deque`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/mod.rs#L1808).
