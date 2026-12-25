# `BinaryHeap`: removing the greatest item with `pop` and `pop_if`

## `pop`

```rust
pub fn pop(&mut self) -> Option<T>
```

`impl<T: Ord, A: Allocator> BinaryHeap<T, A>`. Stable since 1.0.0.

Removes the greatest item from the binary heap and returns it, or `None` if it
is empty.

### Examples

Basic usage:

```rust
use std::collections::BinaryHeap;
let mut heap = BinaryHeap::from([1, 3]);

assert_eq!(heap.pop(), Some(3));
assert_eq!(heap.pop(), Some(1));
assert_eq!(heap.pop(), None);
```

### Time complexity

The worst case cost of `pop` on a heap containing *n* elements is *O*(log(*n*)).

## `pop_if`

```rust
pub fn pop_if(&mut self, predicate: impl FnOnce(&T) -> bool) -> Option<T>
```

`impl<T: Ord, A: Allocator> BinaryHeap<T, A>`. Nightly-only: `binary_heap_pop_if`.

Removes and returns the greatest item from the binary heap if the predicate
returns `true`, or [`None`](../../../../core/option/option-enum/option-enum.md) if the predicate returns false or the heap
is empty (the predicate will not be called in that case).

### Examples

```rust
#![feature(binary_heap_pop_if)]
use std::collections::BinaryHeap;
let mut heap = BinaryHeap::from([1, 2]);
let pred = |x: &i32| *x % 2 == 0;

assert_eq!(heap.pop_if(pred), Some(2));
assert_eq!(heap.as_slice(), [1]);
assert_eq!(heap.pop_if(pred), None);
assert_eq!(heap.as_slice(), [1]);
```

### Time complexity

The worst case cost of `pop_if` on a heap containing *n* elements is *O*(log(*n*)).

Source: [`binary_heap`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/binary_heap/mod.rs#L674).
