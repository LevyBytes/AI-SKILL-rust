# `std::iter::Copied` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct Copied<I> { /* private fields */ }
```

`std::iter::Copied`, also `core::iter::Copied`. Stable since 1.36.0.

An iterator that copies the elements of an underlying iterator.

This `struct` is created by the [`copied`](../iterator-trait/adapting/copied-and-cloned.md#copied) method on [`Iterator`](../iterator-trait/iterator-trait-and-item.md). See its
documentation for more.

## `Default` for `Copied<I>`

```rust
impl<I: Default> Default for Copied<I> {
    fn default() -> Self;
}
```

Stable since 1.70.0.

Creates a `Copied` iterator from the default value of `I`

```rust
# use core::slice;
# use core::iter::Copied;
let iter: Copied<slice::Iter<'_, u8>> = Default::default();
assert_eq!(iter.len(), 0);
```

## Trait implementations

```rust
impl<I: Clone> Clone for Copied<I>
impl<I: Debug> Debug for Copied<I>
impl<'a, I, T> Iterator for Copied<I> where I: Iterator<Item = &'a T>, T: Copy + 'a
impl<'a, I, T> DoubleEndedIterator for Copied<I> where I: DoubleEndedIterator<Item = &'a T>, T: Copy + 'a
impl<'a, I, T> ExactSizeIterator for Copied<I> where I: ExactSizeIterator<Item = &'a T>, T: Copy + 'a
impl<'a, I, T> FusedIterator for Copied<I> where I: FusedIterator<Item = &'a T>, T: Copy + 'a
impl<'a, I, T> TrustedLen for Copied<I> where I: TrustedLen<Item = &'a T>, T: Copy + 'a
impl<I: Default> Default for Copied<I>
```

Source: [`copied.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/adapters/copied.rs#L19).
