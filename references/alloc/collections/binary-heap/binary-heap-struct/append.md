# `BinaryHeap`: `append`

```rust
pub fn append(&mut self, other: &mut Self)
```

`impl<T: Ord, A: Allocator> BinaryHeap<T, A>`. Stable since 1.11.0.

Moves all the elements of `other` into `self`, leaving `other` empty.

## Examples

Basic usage:

```rust
use std::collections::BinaryHeap;

let mut a = BinaryHeap::from([-10, 1, 2, 3, 3]);
let mut b = BinaryHeap::from([-20, 5, 43]);

a.append(&mut b);

assert_eq!(a.into_sorted_vec(), [-20, -10, 1, 2, 3, 3, 5, 43]);
assert!(b.is_empty());
```

Source: [`binary_heap`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/binary_heap/mod.rs#L998).
