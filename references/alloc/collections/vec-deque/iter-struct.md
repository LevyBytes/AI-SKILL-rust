# `std::collections::vec_deque::Iter` struct

```rust
pub struct Iter<'a, T: 'a> { /* private fields */ }
```

`std::collections::vec_deque::Iter`, also `alloc::collections::vec_deque::Iter`. Stable since 1.0.0.

An iterator over the elements of a `VecDeque`.

This `struct` is created by the [`iter`](vec-deque-struct/accessing-elements/iter-iter-mut-and-into-iterator.md#iter) method on [`super::VecDeque`](vec-deque-struct/vec-deque-struct.md). See its
documentation for more.

## `as_slices`

```rust
pub fn as_slices(&self) -> (&'a [T], &'a [T])
```

`impl<'a, T> Iter<'a, T>`. Nightly-only: `vec_deque_iter_as_slices`.

Views the underlying data as a pair of subslices of the original data.

The slices contain, in order, the contents of the deque not yet yielded
by the iterator.

This has the same lifetime as the original `VecDeque`, and so the
iterator can continue to be used while this exists.

### Examples

```rust
#![feature(vec_deque_iter_as_slices)]

use std::collections::VecDeque;

let mut deque = VecDeque::new();
deque.push_back(0);
deque.push_back(1);
deque.push_back(2);
deque.push_front(10);
deque.push_front(9);
deque.push_front(8);

let mut iter = deque.iter();
iter.next();
iter.next_back();

assert_eq!(iter.as_slices(), (&[9, 10][..], &[0, 1][..]));
```

## `Default` for `Iter<'_, T>`

```rust
impl<T> Default for Iter<'_, T> {
    fn default() -> Self;
}
```

Stable since 1.82.0.

Creates an empty `vec_deque::Iter`.

```rust
# use std::collections::vec_deque;
let iter: vec_deque::Iter<'_, u8> = Default::default();
assert_eq!(iter.len(), 0);
```

## Trait implementations

```rust
impl<T: Debug> Debug for Iter<'_, T>
impl<T> Default for Iter<'_, T>
impl<T> Clone for Iter<'_, T>
impl<'a, T> Iterator for Iter<'a, T>
impl<'a, T> DoubleEndedIterator for Iter<'a, T>
impl<T> ExactSizeIterator for Iter<'_, T>
impl<T> FusedIterator for Iter<'_, T>
impl<T> TrustedLen for Iter<'_, T>
```

Source: [`iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/iter.rs#L13).
