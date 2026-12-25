# `std::collections::binary_heap::Iter` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct Iter<'a, T: 'a> { /* private fields */ }
```

`std::collections::binary_heap::Iter`, also `alloc::collections::binary_heap::Iter`. Stable since 1.0.0.

An iterator over the elements of a `BinaryHeap`.

This `struct` is created by [`BinaryHeap::iter()`](binary-heap-struct/iter-into-iter-sorted-and-into-iterator.md#iter). See its
documentation for more.

## `Default` for `Iter<'_, T>`

```rust
impl<T> Default for Iter<'_, T> {
    fn default() -> Self;
}
```

Stable since 1.82.0.

Creates an empty `binary_heap::Iter`.

```rust
# use std::collections::binary_heap;
let iter: binary_heap::Iter<'_, u8> = Default::default();
assert_eq!(iter.len(), 0);
```

## Trait implementations

```rust
impl<T> Default for Iter<'_, T>
impl<T: Debug> Debug for Iter<'_, T>
impl<T> Clone for Iter<'_, T>
impl<'a, T> Iterator for Iter<'a, T>
impl<'a, T> DoubleEndedIterator for Iter<'a, T>
impl<T> ExactSizeIterator for Iter<'_, T>
impl<T> FusedIterator for Iter<'_, T>
```

Source: [`binary_heap`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/binary_heap/mod.rs#L1615).
