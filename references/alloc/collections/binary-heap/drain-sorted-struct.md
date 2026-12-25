# `std::collections::binary_heap::DrainSorted` struct

```rust
pub struct DrainSorted<'a, T: Ord, A: Allocator = Global> { /* private fields */ }
```

`std::collections::binary_heap::DrainSorted`, also `alloc::collections::binary_heap::DrainSorted`. Nightly-only: `binary_heap_drain_sorted`.

A draining iterator over the elements of a `BinaryHeap`.

This `struct` is created by [`BinaryHeap::drain_sorted()`](binary-heap-struct/drain-and-drain-sorted.md#drain_sorted). See its
documentation for more.

## `allocator`

```rust
pub fn allocator(&self) -> &A
```

`impl<'a, T: Ord, A: Allocator> DrainSorted<'a, T, A>`. Nightly-only: `allocator_ext`.

Returns a reference to the underlying allocator.

## `Drop` for `DrainSorted<'a, T, A>`

```rust
impl<'a, T: Ord, A: Allocator> Drop for DrainSorted<'a, T, A> {
    fn drop(&mut self);
}
```

Nightly-only: `binary_heap_drain_sorted`.

Removes heap elements in heap order.

## Trait implementations

```rust
impl<'a, T: Debug + Ord, A: Debug + Allocator> Debug for DrainSorted<'a, T, A>
impl<'a, T: Ord, A: Allocator> Drop for DrainSorted<'a, T, A>
impl<T: Ord, A: Allocator> Iterator for DrainSorted<'_, T, A>
impl<T: Ord, A: Allocator> ExactSizeIterator for DrainSorted<'_, T, A>
impl<T: Ord, A: Allocator> FusedIterator for DrainSorted<'_, T, A>
impl<T: Ord, A: Allocator> TrustedLen for DrainSorted<'_, T, A>
```

Source: [`binary_heap`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/binary_heap/mod.rs#L1904).
