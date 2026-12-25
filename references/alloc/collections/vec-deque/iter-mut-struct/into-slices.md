# `std::collections::vec_deque::IterMut`: `into_slices`

```rust
pub fn into_slices(self) -> (&'a mut [T], &'a mut [T])
```

`impl<'a, T> IterMut<'a, T>`. Nightly-only: `vec_deque_iter_as_slices`.

Views the underlying data as a pair of subslices of the original data.

The slices contain, in order, the contents of the deque not yet yielded
by the iterator.

To avoid creating `&mut` references that alias, this is forced to
consume the iterator.

## Examples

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

let slices = iter.into_slices();
slices.0[0] = 42;
slices.1[0] = 24;
assert_eq!(deque.as_slices(), (&[8, 42, 10][..], &[24, 1, 2][..]));
```

Source: [`iter_mut.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/iter_mut.rs#L56).
