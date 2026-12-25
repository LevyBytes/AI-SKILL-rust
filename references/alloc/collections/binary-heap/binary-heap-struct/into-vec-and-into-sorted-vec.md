# `BinaryHeap`: turning a heap into a vector with `into_vec` and `into_sorted_vec`

## `into_sorted_vec`

```rust
#[must_use = "`self` will be dropped if the result is not used"]
pub fn into_sorted_vec(self) -> Vec<T, A>
```

`impl<T: Ord, A: Allocator> BinaryHeap<T, A>`. Stable since 1.5.0.

Consumes the `BinaryHeap` and returns a vector in sorted
(ascending) order.

### Examples

Basic usage:

```rust
use std::collections::BinaryHeap;

let mut heap = BinaryHeap::from([1, 2, 4, 5, 7]);
heap.push(6);
heap.push(3);

let vec = heap.into_sorted_vec();
assert_eq!(vec, [1, 2, 3, 4, 5, 6, 7]);
```

## `into_vec`

```rust
#[must_use = "`self` will be dropped if the result is not used"]
pub fn into_vec(self) -> Vec<T, A>
```

`impl<T, A: Allocator> BinaryHeap<T, A>`. Stable since 1.5.0.

Consumes the `BinaryHeap` and returns the underlying vector
in arbitrary order.

### Examples

Basic usage:

```rust
use std::collections::BinaryHeap;
let heap = BinaryHeap::from([1, 2, 3, 4, 5, 6, 7]);
let vec = heap.into_vec();

// Will print in some order
for x in vec {
    println!("{x}");
}
```

Source: [`binary_heap`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/binary_heap/mod.rs#L773).
