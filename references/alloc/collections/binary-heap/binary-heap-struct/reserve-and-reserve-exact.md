# `BinaryHeap`: reserving capacity with `reserve` and `reserve_exact`

## `reserve_exact`

```rust
pub fn reserve_exact(&mut self, additional: usize)
```

`impl<T, A: Allocator> BinaryHeap<T, A>`. Stable since 1.0.0.

Reserves the minimum capacity for at least `additional` elements more than
the current length. Unlike [`reserve`](#reserve), this will not
deliberately over-allocate to speculatively avoid frequent allocations.
After calling `reserve_exact`, capacity will be greater than or equal to
`self.len() + additional`. Does nothing if the capacity is already
sufficient.

### Panics

Panics if the new capacity overflows [`usize`](../../../../core/primitive-types/integer-types/unsigned-types.md).

### Examples

Basic usage:

```rust
use std::collections::BinaryHeap;
let mut heap = BinaryHeap::new();
heap.reserve_exact(100);
assert!(heap.capacity() >= 100);
heap.push(4);
```

## `reserve`

```rust
pub fn reserve(&mut self, additional: usize)
```

`impl<T, A: Allocator> BinaryHeap<T, A>`. Stable since 1.0.0.

Reserves capacity for at least `additional` elements more than the
current length. The allocator may reserve more space to speculatively
avoid frequent allocations. After calling `reserve`,
capacity will be greater than or equal to `self.len() + additional`.
Does nothing if capacity is already sufficient.

### Panics

Panics if the new capacity overflows [`usize`](../../../../core/primitive-types/integer-types/unsigned-types.md).

### Examples

Basic usage:

```rust
use std::collections::BinaryHeap;
let mut heap = BinaryHeap::new();
heap.reserve(100);
assert!(heap.capacity() >= 100);
heap.push(4);
```

Source: [`binary_heap`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/binary_heap/mod.rs#L1195).
