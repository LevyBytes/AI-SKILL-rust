# `Vec`: `From` conversions with `BinaryHeap` and `VecDeque`

## `From<Vec<T, A>>` for `BinaryHeap<T, A>`

```rust
impl<T: Ord, A: AllocatorNightly> From<Vec<T, A>> for BinaryHeap<T, A> {
    fn from(vec: Vec<T, A>) -> BinaryHeap<T, A>;
}
```

Stable since 1.5.0.

Converts a `Vec<T>` into a `BinaryHeap<T>`.

This conversion happens in-place, and has *O*(*n*) time complexity.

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

## `From<Vec<T, A>>` for `VecDeque<T, A>`

```rust
impl<T, A: AllocatorNightly> From<Vec<T, A>> for VecDeque<T, A> {
    fn from(other: Vec<T, A>) -> Self;
}
```

Stable since 1.10.0.

Turn a [`Vec<T>`](../vec-struct.md) into a [`VecDeque<T>`](../../../collections/vec-deque/vec-deque-struct/vec-deque-struct.md).

This conversion is guaranteed to run in *O*(1) time
and to not re-allocate the `Vec`'s buffer or allocate
any additional memory.

## `From<VecDeque<T, A>>` for `Vec<T, A>`

```rust
impl<T, A: Allocator> From<VecDeque<T, A>> for Vec<T, A> {
    fn from(other: VecDeque<T, A>) -> Self;
}
```

Stable since 1.10.0.

Turn a [`VecDeque<T>`](../../../collections/vec-deque/vec-deque-struct/vec-deque-struct.md) into a [`Vec<T>`](../vec-struct.md).

This never needs to re-allocate, but does need to do *O*(*n*) data movement if
the circular buffer doesn't happen to be at the beginning of the allocation.

### Examples

```rust
use std::collections::VecDeque;

// This one is *O*(1).
let deque: VecDeque<_> = (1..5).collect();
let ptr = deque.as_slices().0.as_ptr();
let vec = Vec::from(deque);
assert_eq!(vec, [1, 2, 3, 4]);
assert_eq!(vec.as_ptr(), ptr);

// This one needs data rearranging.
let mut deque: VecDeque<_> = (1..5).collect();
deque.push_front(9);
deque.push_front(8);
let ptr = deque.as_slices().1.as_ptr();
let vec = Vec::from(deque);
assert_eq!(vec, [8, 9, 1, 2, 3, 4]);
assert_eq!(vec.as_ptr(), ptr);
```

Source: [`binary_heap`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/binary_heap/mod.rs#L1966), [`vec_deque`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/mod.rs).
