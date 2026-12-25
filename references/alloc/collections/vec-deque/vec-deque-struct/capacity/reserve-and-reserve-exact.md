# `VecDeque`: reserving capacity with `reserve` and `reserve_exact`

## `reserve_exact`

```rust
pub fn reserve_exact(&mut self, additional: usize)
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.0.0.

Reserves the minimum capacity for at least `additional` more elements to be inserted in the
given deque. Does nothing if the capacity is already sufficient.

[The allocator may give more space than requested; when to prefer `reserve`](../../../../vec/vec-struct/capacity/reserve-and-reserve-exact.md#reserve_exact); [`reserve`](#reserve).

### Panics

Panics if the new capacity overflows `usize`.

### Examples

```rust
use std::collections::VecDeque;

let mut buf: VecDeque<i32> = [1].into();
buf.reserve_exact(10);
assert!(buf.capacity() >= 11);
```

## `reserve`

```rust
pub fn reserve(&mut self, additional: usize)
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.0.0.

Reserves capacity for at least `additional` more elements to be inserted in the given
deque. The collection may reserve more space to speculatively avoid frequent reallocations.

### Panics

Panics if the new capacity overflows `usize`.

### Examples

```rust
use std::collections::VecDeque;

let mut buf: VecDeque<i32> = [1].into();
buf.reserve(10);
assert!(buf.capacity() >= 11);
```

Source: [`vec_deque`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/mod.rs#L1110).
