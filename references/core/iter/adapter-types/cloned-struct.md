# `std::iter::Cloned` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct Cloned<I> { /* private fields */ }
```

`std::iter::Cloned`, also `core::iter::Cloned`. Stable since 1.1.0.

An iterator that clones the elements of an underlying iterator.

This `struct` is created by the [`cloned`](../iterator-trait/adapting/copied-and-cloned.md#cloned) method on [`Iterator`](../iterator-trait/iterator-trait-and-item.md). See its
documentation for more.

## `Default` for `Cloned<I>`

```rust
impl<I: Default> Default for Cloned<I> {
    fn default() -> Self;
}
```

Stable since 1.70.0.

Creates a `Cloned` iterator from the default value of `I`

```rust
# use core::slice;
# use core::iter::Cloned;
let iter: Cloned<slice::Iter<'_, u8>> = Default::default();
assert_eq!(iter.len(), 0);
```

## Trait implementations

```rust
impl<I: Clone> Clone for Cloned<I>
impl<I: Debug> Debug for Cloned<I>
impl<'a, I, T> Iterator for Cloned<I> where I: Iterator<Item = &'a T>, T: Clone + 'a
impl<'a, I, T> DoubleEndedIterator for Cloned<I> where I: DoubleEndedIterator<Item = &'a T>, T: Clone + 'a
impl<'a, I, T> ExactSizeIterator for Cloned<I> where I: ExactSizeIterator<Item = &'a T>, T: Clone + 'a
impl<'a, I, T> FusedIterator for Cloned<I> where I: FusedIterator<Item = &'a T>, T: Clone + 'a
impl<'a, I, T> TrustedLen for Cloned<I> where I: TrustedLen<Item = &'a T>, T: Clone + 'a
impl<I: Default> Default for Cloned<I>
```

Source: [`cloned.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/adapters/cloned.rs#L18).
