# `VecDeque`: `drain`

```rust
pub fn drain<R>(&mut self, range: R) -> Drain<'_, T, A>
where
    R: RangeBounds<usize>,
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.6.0.

Removes the specified range from the deque in bulk, returning all
removed elements as an iterator. If the iterator is dropped before
being fully consumed, it drops the remaining removed elements.

The returned iterator keeps a mutable borrow on the queue to optimize
its implementation.

## Panics

Panics if the range has `start_bound > end_bound`, or, if the range is
bounded on either end and past the length of the deque.

## Leaking

If the returned iterator goes out of scope without being dropped (due to
[`mem::forget`](../../../../../core/mem/forget-and-forget-unsized.md), for example), the deque may have lost and leaked
elements arbitrarily, including elements outside the range.

## Examples

```rust
use std::collections::VecDeque;

let mut deque: VecDeque<_> = [1, 2, 3].into();
let drained = deque.drain(2..).collect::<VecDeque<_>>();
assert_eq!(drained, [3]);
assert_eq!(deque, [1, 2]);

// A full range clears all contents, like `clear()` does
deque.drain(..);
assert!(deque.is_empty());
```

Source: [`vec_deque`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/mod.rs#L1984).
