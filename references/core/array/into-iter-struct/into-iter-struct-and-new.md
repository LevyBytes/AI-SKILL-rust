# `std::array::IntoIter` struct and its deprecated `new`

## `std::array::IntoIter` struct

```rust
pub struct IntoIter<T, const N: usize> { /* private fields */ }
```

`std::array::IntoIter`, also `core::array::IntoIter`.

Stable since 1.51.0.

A by-value [array](../../primitive-types/array-type/array-type.md) iterator.

### Trait implementations

```rust
impl<T: Clone, const N: usize> Clone for IntoIter<T, N>
impl<T, const N: usize> Default for IntoIter<T, N>
impl<T, const N: usize> Iterator for IntoIter<T, N>
impl<T, const N: usize> DoubleEndedIterator for IntoIter<T, N>
impl<T, const N: usize> Drop for IntoIter<T, N>
impl<T, const N: usize> ExactSizeIterator for IntoIter<T, N>
impl<T, const N: usize> FusedIterator for IntoIter<T, N>
impl<T, const N: usize> TrustedLen for IntoIter<T, N>
impl<T: Debug, const N: usize> Debug for IntoIter<T, N>
```

## `new`

```rust
pub fn new(array: [T; N]) -> Self
```

`impl<T, const N: usize> IntoIter<T, N>`. Stable since 1.51.0. Deprecated since 1.59.0: use `IntoIterator::into_iter` instead.

Creates a new iterator over the given `array`.

Source: [`iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/array/iter.rs#L20).
