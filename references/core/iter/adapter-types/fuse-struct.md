# `std::iter::Fuse` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct Fuse<I> { /* private fields */ }
```

`std::iter::Fuse`, also `core::iter::Fuse`. Stable since 1.0.0.

An iterator that yields `None` forever after the underlying iterator
yields `None` once.

This `struct` is created by [`Iterator::fuse`](../iterator-trait/adapting/fuse.md). See its documentation
for more.

## `Default` for `Fuse<I>`

```rust
impl<I: Default> Default for Fuse<I> {
    fn default() -> Self;
}
```

Stable since 1.70.0.

Creates a `Fuse` iterator from the default value of `I`.

```rust
# use core::slice;
# use std::iter::Fuse;
let iter: Fuse<slice::Iter<'_, u8>> = Default::default();
assert_eq!(iter.len(), 0);
```

This is equivalent to `I::default().fuse()`[^fuse_note]; e.g. if
`I::default()` is not an empty iterator, then this will not be
an empty iterator.

```rust
# use std::iter::Fuse;
#[derive(Default)]
struct Fourever;

impl Iterator for Fourever {
    type Item = u32;
    fn next(&mut self) -> Option<u32> {
        Some(4)
    }
}

let mut iter: Fuse<Fourever> = Default::default();
assert_eq!(iter.next(), Some(4));
```

[^fuse_note]: if `I` does not override `Iterator::fuse`'s default implementation

## Trait implementations

```rust
impl<I: Clone> Clone for Fuse<I>
impl<I: Debug> Debug for Fuse<I>
impl<I> FusedIterator for Fuse<I> where I: Iterator
impl<I> Iterator for Fuse<I> where I: Iterator
impl<I> DoubleEndedIterator for Fuse<I> where I: DoubleEndedIterator
impl<I> ExactSizeIterator for Fuse<I> where I: ExactSizeIterator
impl<I: Default> Default for Fuse<I>
impl<I> TrustedLen for Fuse<I> where I: TrustedLen
```

Source: [`fuse.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/adapters/fuse.rs#L18).
