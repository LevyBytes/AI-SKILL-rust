# `VecDeque`: shortening with `truncate`, `retain_back` and `truncate_to_range`

## `truncate`

```rust
pub fn truncate(&mut self, len: usize)
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.16.0.

Shortens the deque, keeping the first `len` elements and dropping
the rest.

If `len` is greater or equal to the deque's current length, this has
no effect.

### Examples

```rust
use std::collections::VecDeque;

let mut buf = VecDeque::new();
buf.push_back(5);
buf.push_back(10);
buf.push_back(15);
assert_eq!(buf, [5, 10, 15]);
buf.truncate(1);
assert_eq!(buf, [5]);
```

## `retain_back`

```rust
pub fn retain_back(&mut self, len: usize)
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.99.0.

Shortens the deque, keeping the last `len` elements and dropping
the rest.

If `len` is greater or equal to the deque's current length, this has
no effect.

### Examples

```rust
use std::collections::VecDeque;

let mut buf = VecDeque::new();
buf.push_front(5);
buf.push_front(10);
buf.push_front(15);
assert_eq!(buf, [15, 10, 5]);
assert_eq!(buf.as_slices(), (&[15, 10, 5][..], &[][..]));
buf.retain_back(1);
assert_eq!(buf.as_slices(), (&[5][..], &[][..]));
```

## `truncate_to_range`

```rust
pub fn truncate_to_range<R>(&mut self, range: R)
where
    R: RangeBounds<usize>,
```

`impl<T, A: Allocator> VecDeque<T, A>`. Nightly-only: `vec_deque_retain_range`.

Shortens the deque to the elements within `range`, dropping the rest.

### Panics

Panics if the starting point is greater than the end point or if
the end point is greater than the length of the deque.

### Examples

```rust
# #![feature(vec_deque_retain_range)]
use std::collections::VecDeque;

let mut buf: VecDeque<_> = (0..6).collect();
buf.truncate_to_range(2..5);
assert_eq!(buf, [2, 3, 4]);
```

Source: [`vec_deque`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/mod.rs#L1474).
