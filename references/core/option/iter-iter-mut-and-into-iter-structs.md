# `std::option`: iterator structs `Iter`, `IterMut` and `IntoIter`

## `Iter` struct

```rust
pub struct Iter<'a, A: 'a> { /* private fields */ }
```

`std::option::Iter`, also `core::option::Iter`. Stable since 1.0.0.

An iterator over a reference to the [`Some`](option-enum/option-enum.md) variant of an [`Option`](option-enum/option-enum.md).

The iterator yields one value if the [`Option`](option-enum/option-enum.md) is a [`Some`](option-enum/option-enum.md), otherwise none.

This `struct` is created by the [`Option::iter`](option-enum/iter-iter-mut-and-into-iterator.md#iter) function.

### Trait implementations

```rust
impl<'a, A: Debug + 'a> Debug for Iter<'a, A>
impl<'a, A> Iterator for Iter<'a, A>
impl<'a, A> DoubleEndedIterator for Iter<'a, A>
impl<A> ExactSizeIterator for Iter<'_, A>
impl<A> FusedIterator for Iter<'_, A>
impl<A> TrustedLen for Iter<'_, A>
impl<A> Clone for Iter<'_, A>
```

## `IterMut` struct

```rust
pub struct IterMut<'a, A: 'a> { /* private fields */ }
```

`std::option::IterMut`, also `core::option::IterMut`. Stable since 1.0.0.

An iterator over a mutable reference to the [`Some`](option-enum/option-enum.md) variant of an [`Option`](option-enum/option-enum.md).

The iterator yields one value if the [`Option`](option-enum/option-enum.md) is a [`Some`](option-enum/option-enum.md), otherwise none.

This `struct` is created by the [`Option::iter_mut`](option-enum/iter-iter-mut-and-into-iterator.md#iter_mut) function.

### Trait implementations

```rust
impl<'a, A: Debug + 'a> Debug for IterMut<'a, A>
impl<'a, A> Iterator for IterMut<'a, A>
impl<'a, A> DoubleEndedIterator for IterMut<'a, A>
impl<A> ExactSizeIterator for IterMut<'_, A>
impl<A> FusedIterator for IterMut<'_, A>
impl<A> TrustedLen for IterMut<'_, A>
```

## `IntoIter` struct

```rust
pub struct IntoIter<A> { /* private fields */ }
```

`std::option::IntoIter`, also `core::option::IntoIter`. Stable since 1.0.0.

An iterator over the value in [`Some`](option-enum/option-enum.md) variant of an [`Option`](option-enum/option-enum.md).

The iterator yields one value if the [`Option`](option-enum/option-enum.md) is a [`Some`](option-enum/option-enum.md), otherwise none.

This `struct` is created by the [`Option::into_iter`](option-enum/iter-iter-mut-and-into-iterator.md) function.

### Trait implementations

```rust
impl<A: Clone> Clone for IntoIter<A>
impl<A: Debug> Debug for IntoIter<A>
impl<A> Iterator for IntoIter<A>
impl<A> DoubleEndedIterator for IntoIter<A>
impl<A> ExactSizeIterator for IntoIter<A>
impl<A> FusedIterator for IntoIter<A>
impl<A> TrustedLen for IntoIter<A>
```

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs#L2534).
