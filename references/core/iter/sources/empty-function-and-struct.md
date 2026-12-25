# `std::iter::empty` and `Empty`: an iterator without elements

## `empty`

```rust
pub const fn empty<T>() -> Empty<T>
```

`std::iter::empty`, also `core::iter::empty`. Stable since 1.2.0; const since 1.32.0.

Creates an iterator that yields nothing.

### Examples

Basic usage:

```rust
use std::iter;

// this could have been an iterator over i32, but alas, it's just not.
let mut nope = iter::empty::<i32>();

assert_eq!(None, nope.next());
```

## `Empty` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct Empty<T>(/* private fields */);
```

`std::iter::Empty`, also `core::iter::Empty`. Stable since 1.2.0.

An iterator that yields nothing.

This `struct` is created by the [`empty()`](#empty) function. See its documentation for more.

### Trait implementations

```rust
impl<T> Debug for Empty<T>
impl<T> Iterator for Empty<T>
impl<T> DoubleEndedIterator for Empty<T>
impl<T> ExactSizeIterator for Empty<T>
impl<T> TrustedLen for Empty<T>
impl<T> FusedIterator for Empty<T>
impl<T> Clone for Empty<T>
impl<T> Default for Empty<T>
```

Source: [`empty.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/sources/empty.rs#L20).
