# `BinaryHeap`: iterating with `iter`, `into_iter_sorted` and `IntoIterator`

## `iter`

```rust
pub fn iter(&self) -> Iter<'_, T>
```

`impl<T, A: Allocator> BinaryHeap<T, A>`. Stable since 1.0.0.

Returns an iterator visiting all values in the underlying vector, in
arbitrary order.

### Examples

Basic usage:

```rust
use std::collections::BinaryHeap;
let heap = BinaryHeap::from([1, 2, 3, 4]);

// Print 1, 2, 3, 4 in arbitrary order
for x in heap.iter() {
    println!("{x}");
}
```

## `into_iter_sorted`

```rust
pub fn into_iter_sorted(self) -> IntoIterSorted<T, A>
```

`impl<T, A: Allocator> BinaryHeap<T, A>`. Nightly-only: `binary_heap_into_iter_sorted`.

Returns an iterator which retrieves elements in heap order.

This method consumes the original heap.

### Examples

Basic usage:

```rust
#![feature(binary_heap_into_iter_sorted)]
use std::collections::BinaryHeap;
let heap = BinaryHeap::from([1, 2, 3, 4, 5]);

assert_eq!(heap.into_iter_sorted().take(2).collect::<Vec<_>>(), [5, 4]);
```

## `IntoIterator` for `BinaryHeap<T, A>`

```rust
impl<T, A: Allocator> IntoIterator for BinaryHeap<T, A> {
    fn into_iter(self) -> IntoIter<T, A>;
}
```

Stable since 1.0.0.

Creates a consuming iterator, that is, one that moves each value out of
the binary heap in arbitrary order. The binary heap cannot be used
after calling this.

### Examples

Basic usage:

```rust
use std::collections::BinaryHeap;
let heap = BinaryHeap::from([1, 2, 3, 4]);

// Print 1, 2, 3, 4 in arbitrary order
for x in heap.into_iter() {
    // x has type i32, not &i32
    println!("{x}");
}
```

Source: [`binary_heap`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/binary_heap/mod.rs#L1099).
