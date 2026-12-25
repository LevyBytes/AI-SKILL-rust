# `VecDeque`: iterating over a range with `range` and `range_mut`

## `range`

```rust
pub fn range<R>(&self, range: R) -> Iter<'_, T>
where
    R: RangeBounds<usize>,
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.51.0.

Creates an iterator that covers the specified range in the deque.

### Panics

Panics if the range has `start_bound > end_bound`, or, if the range is
bounded on either end and past the length of the deque.

### Examples

```rust
use std::collections::VecDeque;

let deque: VecDeque<_> = [1, 2, 3].into();
let range = deque.range(2..).copied().collect::<VecDeque<_>>();
assert_eq!(range, [3]);

// A full range covers all contents
let all = deque.range(..);
assert_eq!(all.len(), 3);
```

## `range_mut`

```rust
pub fn range_mut<R>(&mut self, range: R) -> IterMut<'_, T>
where
    R: RangeBounds<usize>,
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.51.0.

Creates an iterator that covers the specified mutable range in the deque.

### Panics

Panics if the range has `start_bound > end_bound`, or, if the range is
bounded on either end and past the length of the deque.

### Examples

```rust
use std::collections::VecDeque;

let mut deque: VecDeque<_> = [1, 2, 3].into();
for v in deque.range_mut(2..) {
  *v *= 2;
}
assert_eq!(deque, [1, 2, 6]);

// A full range covers all contents
for v in deque.range_mut(..) {
  *v *= 2;
}
assert_eq!(deque, [2, 4, 12]);
```

Source: [`vec_deque`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/mod.rs#L1894).
