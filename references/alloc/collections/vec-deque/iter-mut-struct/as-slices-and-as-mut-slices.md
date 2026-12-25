# `std::collections::vec_deque::IterMut`: the remaining elements with `as_slices` and `as_mut_slices`

## `as_slices`

```rust
pub fn as_slices(&self) -> (&[T], &[T])
```

`impl<'a, T> IterMut<'a, T>`. Nightly-only: `vec_deque_iter_as_slices`.

Views the underlying data as a pair of subslices of the original data.

The slices contain, in order, the contents of the deque not yet yielded
by the iterator.

To avoid creating `&mut [T]` references that alias, the returned slices
borrow their lifetimes from the iterator the method is applied on.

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

let mut iter = deque.iter_mut();
iter.next();
iter.next_back();

assert_eq!(iter.as_slices(), (&[9, 10][..], &[0, 1][..]));
```

## `as_mut_slices`

```rust
pub fn as_mut_slices(&mut self) -> (&mut [T], &mut [T])
```

`impl<'a, T> IterMut<'a, T>`. Nightly-only: `vec_deque_iter_as_slices`.

Views the underlying data as a pair of subslices of the original data.

The slices contain, in order, the contents of the deque not yet yielded
by the iterator.

To avoid creating `&mut [T]` references that alias, the returned slices
borrow their lifetimes from the iterator the method is applied on.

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

let mut iter = deque.iter_mut();
iter.next();
iter.next_back();

iter.as_mut_slices().0[0] = 42;
iter.as_mut_slices().1[0] = 24;
assert_eq!(deque.as_slices(), (&[8, 42, 10][..], &[24, 1, 2][..]));
```

Source: [`iter_mut.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/iter_mut.rs#L90).
