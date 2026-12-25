# `std::boxed::BoxedArrayIntoIter` struct

```rust
pub struct BoxedArrayIntoIter<T, const N: usize, A: Allocator = Global> { /* private fields */ }
```

`std::boxed::BoxedArrayIntoIter`, also `alloc::boxed::BoxedArrayIntoIter`. Stable since 1.99.0.

A by-value `Box<[T; N]>` iterator.

## `as_slice`

```rust
pub fn as_slice(&self) -> &[T]
```

`impl<T, const N: usize, A: Allocator> BoxedArrayIntoIter<T, N, A>`. Stable since 1.99.0.

Returns an immutable slice of all elements that have not been yielded
yet.

## `as_mut_slice`

```rust
pub fn as_mut_slice(&mut self) -> &mut [T]
```

`impl<T, const N: usize, A: Allocator> BoxedArrayIntoIter<T, N, A>`. Stable since 1.99.0.

Returns a mutable slice of all elements that have not been yielded yet.

## Trait implementations

```rust
impl<T, const N: usize, A: Allocator> Iterator for BoxedArrayIntoIter<T, N, A>
impl<T, const N: usize, A: Allocator> DoubleEndedIterator for BoxedArrayIntoIter<T, N, A>
impl<T, const N: usize, A: Allocator> ExactSizeIterator for BoxedArrayIntoIter<T, N, A>
impl<T, const N: usize, A: Allocator> FusedIterator for BoxedArrayIntoIter<T, N, A>
impl<T, const N: usize, A: Allocator> TrustedLen for BoxedArrayIntoIter<T, N, A>
impl<T: Clone, const N: usize, A: Clone + Allocator> Clone for BoxedArrayIntoIter<T, N, A>
impl<T: Debug, const N: usize, A: Allocator> Debug for BoxedArrayIntoIter<T, N, A>
```

Source: [`iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed/iter.rs#L233).
