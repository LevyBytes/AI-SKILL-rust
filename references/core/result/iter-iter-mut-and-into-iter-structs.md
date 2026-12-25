# `std::result`: iterator structs `Iter`, `IterMut` and `IntoIter`

## `Iter` struct

```rust
pub struct Iter<'a, T: 'a> { /* private fields */ }
```

`std::result::Iter`, also `core::result::Iter`. Stable since 1.0.0.

An iterator over a reference to the [`Ok`](result-enum/result-enum.md) variant of a [`Result`](result-enum/result-enum.md).

The iterator yields one value if the result is [`Ok`](result-enum/result-enum.md), otherwise none.

Created by [`Result::iter`](result-enum/iter-iter-mut-and-into-iterator.md#iter).

### Trait implementations

```rust
impl<'a, T: Debug + 'a> Debug for Iter<'a, T>
impl<'a, T> Iterator for Iter<'a, T>
impl<'a, T> DoubleEndedIterator for Iter<'a, T>
impl<T> ExactSizeIterator for Iter<'_, T>
impl<T> FusedIterator for Iter<'_, T>
impl<A> TrustedLen for Iter<'_, A>
impl<T> Clone for Iter<'_, T>
```

## `IterMut` struct

```rust
pub struct IterMut<'a, T: 'a> { /* private fields */ }
```

`std::result::IterMut`, also `core::result::IterMut`. Stable since 1.0.0.

An iterator over a mutable reference to the [`Ok`](result-enum/result-enum.md) variant of a [`Result`](result-enum/result-enum.md).

Created by [`Result::iter_mut`](result-enum/iter-iter-mut-and-into-iterator.md#iter_mut).

### Trait implementations

```rust
impl<'a, T: Debug + 'a> Debug for IterMut<'a, T>
impl<'a, T> Iterator for IterMut<'a, T>
impl<'a, T> DoubleEndedIterator for IterMut<'a, T>
impl<T> ExactSizeIterator for IterMut<'_, T>
impl<T> FusedIterator for IterMut<'_, T>
impl<A> TrustedLen for IterMut<'_, A>
```

## `IntoIter` struct

```rust
pub struct IntoIter<T> { /* private fields */ }
```

`std::result::IntoIter`, also `core::result::IntoIter`. Stable since 1.0.0.

An iterator over the value in a [`Ok`](result-enum/result-enum.md) variant of a [`Result`](result-enum/result-enum.md).

The iterator yields one value if the result is [`Ok`](result-enum/result-enum.md), otherwise none.

This struct is created by the [`into_iter`](../iter/into-iterator-item-and-into-iter.md#into_iter) method on
[`Result`](result-enum/result-enum.md) (provided by the [`IntoIterator`](../iter/into-iterator-trait.md) trait).

### Trait implementations

```rust
impl<T: Clone> Clone for IntoIter<T>
impl<T: Debug> Debug for IntoIter<T>
impl<T> Iterator for IntoIter<T>
impl<T> DoubleEndedIterator for IntoIter<T>
impl<T> ExactSizeIterator for IntoIter<T>
impl<T> FusedIterator for IntoIter<T>
impl<A> TrustedLen for IntoIter<A>
```

Source: [`result.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/result.rs#L1978).
