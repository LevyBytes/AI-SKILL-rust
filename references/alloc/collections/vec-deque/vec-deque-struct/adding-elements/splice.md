# `VecDeque`: `splice`

```rust
pub fn splice<R, I>(&mut self, range: R, replace_with: I) -> Splice<'_, I::IntoIter, A>
where
    R: RangeBounds<usize>,
    I: IntoIterator<Item = T>,
```

`impl<T, A: Allocator> VecDeque<T, A>`. Nightly-only: `deque_extend_front`.

Creates a splicing iterator that replaces the specified range in the deque with the given
`replace_with` iterator and yields the removed items. `replace_with` does not need to be the
same length as `range`.

`range` is removed even if the `Splice` iterator is not consumed before it is dropped.

It is unspecified how many elements are removed from the deque if the `Splice` value is
leaked.

The input iterator `replace_with` is only consumed when the `Splice` value is dropped.

This is optimal if:

* The tail (elements in the deque after `range`) is empty,
* or `replace_with` yields fewer or equal elements than `range`'s length
* or the lower bound of its `size_hint()` is exact.

Otherwise, a temporary vector is allocated and the tail is moved twice.

## Panics

Panics if the range has `start_bound > end_bound`, or, if the range is
bounded on either end and past the length of the deque.

## Examples

```rust
# #![feature(deque_extend_front)]
# use std::collections::VecDeque;

let mut v = VecDeque::from(vec![1, 2, 3, 4]);
let new = [7, 8, 9];
let u: Vec<_> = v.splice(1..3, new).collect();
assert_eq!(v, [1, 7, 8, 9, 4]);
assert_eq!(u, [2, 3]);
```

Using `splice` to insert new items into a vector efficiently at a specific position
indicated by an empty range:

```rust
# #![feature(deque_extend_front)]
# use std::collections::VecDeque;

let mut v = VecDeque::from(vec![1, 5]);
let new = [2, 3, 4];
v.splice(1..1, new);
assert_eq!(v, [1, 2, 3, 4, 5]);
```

Source: [`vec_deque`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/mod.rs#L2075).
