# `BinaryHeap`: `From` a vector or array, and into a `Vec`

## `From<Vec<T, A>>` for `BinaryHeap<T, A>`

```rust
impl<T: Ord, A: AllocatorNightly> From<Vec<T, A>> for BinaryHeap<T, A> {
    fn from(vec: Vec<T, A>) -> BinaryHeap<T, A>;
}
```

Stable since 1.5.0.

Converts a `Vec<T>` into a `BinaryHeap<T>`.

This conversion happens in-place, and has *O*(*n*) time complexity.

## `From<[T; N]>` for `BinaryHeap<T>`

```rust
impl<T: Ord, const N: usize> From<[T; N]> for BinaryHeap<T> {
    fn from(arr: [T; N]) -> Self;
}
```

Stable since 1.56.0.

```rust
use std::collections::BinaryHeap;

let mut h1 = BinaryHeap::from([1, 4, 2, 3]);
let mut h2: BinaryHeap<_> = [1, 4, 2, 3].into();
while let Some((a, b)) = h1.pop().zip(h2.pop()) {
    assert_eq!(a, b);
}
```

## `From<BinaryHeap<T, A>>` for `Vec<T, A>`

```rust
impl<T, A: Allocator> From<BinaryHeap<T, A>> for Vec<T, A> {
    fn from(heap: BinaryHeap<T, A>) -> Vec<T, A>;
}
```

Stable since 1.5.0.

Converts a `BinaryHeap<T>` into a `Vec<T>`.

This conversion requires no data movement or allocation, and has
constant time complexity.

Source: [`binary_heap`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/binary_heap/mod.rs#L1966).
