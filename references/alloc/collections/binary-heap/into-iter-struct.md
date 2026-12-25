# `std::collections::binary_heap::IntoIter` struct

```rust
pub struct IntoIter<T, A: Allocator = Global> { /* private fields */ }
```

`std::collections::binary_heap::IntoIter`, also `alloc::collections::binary_heap::IntoIter`. Stable since 1.0.0.

An owning iterator over the elements of a `BinaryHeap`.

This `struct` is created by [`BinaryHeap::into_iter()`](binary-heap-struct/iter-into-iter-sorted-and-into-iterator.md)
(provided by the [`IntoIterator`](../../../core/iter/into-iterator-trait.md) trait). See its documentation for more.

## `allocator`

```rust
pub fn allocator(&self) -> &A
```

`impl<T, A: Allocator> IntoIter<T, A>`. Nightly-only: `allocator_ext`.

Returns a reference to the underlying allocator.

## `Default` for `IntoIter<T>`

```rust
impl<T> Default for IntoIter<T> {
    fn default() -> Self;
}
```

Stable since 1.70.0.

Creates an empty `binary_heap::IntoIter`.

```rust
# use std::collections::binary_heap;
let iter: binary_heap::IntoIter<u8> = Default::default();
assert_eq!(iter.len(), 0);
```

## Trait implementations

```rust
impl<T: Clone, A: Clone + Allocator> Clone for IntoIter<T, A>
impl<T: Debug, A: Allocator> Debug for IntoIter<T, A>
impl<T, A: Allocator> Iterator for IntoIter<T, A>
impl<T, A: Allocator> DoubleEndedIterator for IntoIter<T, A>
impl<T, A: Allocator> ExactSizeIterator for IntoIter<T, A>
impl<T, A: Allocator> FusedIterator for IntoIter<T, A>
impl<T> Default for IntoIter<T>
```

Source: [`binary_heap`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/binary_heap/mod.rs#L1694).
