# `VecDeque`: rotating with `rotate_left` and `rotate_right`

## `rotate_left`

```rust
pub fn rotate_left(&mut self, n: usize)
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.36.0.

Rotates the double-ended queue `n` places to the left.

Equivalently,

- Rotates item `n` into the first position.
- Pops the first `n` items and pushes them to the end.
- Rotates `len() - n` places to the right.

### Panics

If `n` is greater than `len()`. Note that `n == len()`
does _not_ panic and is a no-op rotation.

### Complexity

Takes `*O*(min(n, len() - n))` time and no extra space.

### Examples

```rust
use std::collections::VecDeque;

let mut buf: VecDeque<_> = (0..10).collect();

buf.rotate_left(3);
assert_eq!(buf, [3, 4, 5, 6, 7, 8, 9, 0, 1, 2]);

for i in 1..10 {
    assert_eq!(i * 3 % 10, buf[0]);
    buf.rotate_left(3);
}
assert_eq!(buf, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]);
```

## `rotate_right`

```rust
pub fn rotate_right(&mut self, n: usize)
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.36.0.

Rotates the double-ended queue `n` places to the right.

Equivalently,

- Rotates the first item into position `n`.
- Pops the last `n` items and pushes them to the front.
- Rotates `len() - n` places to the left.

### Panics

If `n` is greater than `len()`. Note that `n == len()`
does _not_ panic and is a no-op rotation.

### Complexity

Takes `*O*(min(n, len() - n))` time and no extra space.

### Examples

```rust
use std::collections::VecDeque;

let mut buf: VecDeque<_> = (0..10).collect();

buf.rotate_right(3);
assert_eq!(buf, [7, 8, 9, 0, 1, 2, 3, 4, 5, 6]);

for i in 1..10 {
    assert_eq!(0, buf[i * 3 % 10]);
    buf.rotate_right(3);
}
assert_eq!(buf, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]);
```

Source: [`vec_deque`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/mod.rs#L3197).
