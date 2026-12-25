# `std::iter::Rev` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct Rev<T> { /* private fields */ }
```

`std::iter::Rev`, also `core::iter::Rev`. Stable since 1.0.0.

A double-ended iterator with the direction inverted.

This `struct` is created by the [`rev`](../iterator-trait/adapting/rev.md) method on [`Iterator`](../iterator-trait/iterator-trait-and-item.md). See its
documentation for more.

## `into_inner`

```rust
pub fn into_inner(self) -> T
```

`impl<T> Rev<T>`. Nightly-only: `rev_into_inner`.

Consumes the `Rev`, returning the inner iterator.

### Examples

```rust
#![feature(rev_into_inner)]

let s = "foobar";
let mut rev = s.chars().rev();
assert_eq!(rev.next(), Some('r'));
assert_eq!(rev.next(), Some('a'));
assert_eq!(rev.next(), Some('b'));
assert_eq!(rev.into_inner().collect::<String>(), "foo");
```

## `Default` for `Rev<I>`

```rust
impl<I: Default> Default for Rev<I> {
    fn default() -> Self;
}
```

Stable since 1.70.0.

Creates a `Rev` iterator from the default value of `I`

```rust
# use core::slice;
# use core::iter::Rev;
let iter: Rev<slice::Iter<'_, u8>> = Default::default();
assert_eq!(iter.len(), 0);
```

## Trait implementations

```rust
impl<T: Clone> Clone for Rev<T>
impl<T: Debug> Debug for Rev<T>
impl<I> Iterator for Rev<I> where I: DoubleEndedIterator
impl<I> DoubleEndedIterator for Rev<I> where I: DoubleEndedIterator
impl<I> ExactSizeIterator for Rev<I> where I: ExactSizeIterator + DoubleEndedIterator
impl<I> FusedIterator for Rev<I> where I: FusedIterator + DoubleEndedIterator
impl<I> TrustedLen for Rev<I> where I: TrustedLen + DoubleEndedIterator
impl<I: Default> Default for Rev<I>
```

Source: [`rev.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/adapters/rev.rs#L15).
