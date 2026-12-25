# `VecDeque`: `contains`

```rust
pub fn contains(&self, x: &T) -> bool
where
    T: PartialEq<T>,
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.12.0.

Returns `true` if the deque contains an element equal to the
given value.

This operation is *O*(*n*).

Note that if you have a sorted `VecDeque`, [`binary_search`](binary-search.md) may be faster.

## Examples

```rust
use std::collections::VecDeque;

let mut deque: VecDeque<u32> = VecDeque::new();

deque.push_back(0);
deque.push_back(1);

assert_eq!(deque.contains(&1), true);
assert_eq!(deque.contains(&10), false);
```

Source: [`vec_deque`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/mod.rs#L2127).
