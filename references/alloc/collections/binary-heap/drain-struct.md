# `std::collections::binary_heap::Drain` struct

```rust
pub struct Drain<'a, T: 'a, A: Allocator = Global> { /* private fields */ }
```

`std::collections::binary_heap::Drain`, also `alloc::collections::binary_heap::Drain`. Stable since 1.6.0.

A draining iterator over the elements of a `BinaryHeap`.

This `struct` is created by [`BinaryHeap::drain()`](binary-heap-struct/drain-and-drain-sorted.md#drain). See its
documentation for more.

## `allocator`

```rust
pub fn allocator(&self) -> &A
```

`impl<T, A: Allocator> Drain<'_, T, A>`. Nightly-only: `allocator_ext`.

Returns a reference to the underlying allocator.

## Trait implementations

```rust
impl<'a, T: Debug + 'a, A: Debug + Allocator> Debug for Drain<'a, T, A>
impl<T, A: Allocator> Iterator for Drain<'_, T, A>
impl<T, A: Allocator> DoubleEndedIterator for Drain<'_, T, A>
impl<T, A: Allocator> ExactSizeIterator for Drain<'_, T, A>
impl<T, A: Allocator> FusedIterator for Drain<'_, T, A>
```

Source: [`binary_heap`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/binary_heap/mod.rs#L1847).
