# `BinaryHeap`: creating an empty heap with `new`, `with_capacity` and `Default`

## `new`

```rust
#[must_use]
pub const fn new() -> BinaryHeap<T>
```

`impl<T> BinaryHeap<T>`. Stable since 1.0.0; const since 1.80.0.

Creates an empty `BinaryHeap` as a max-heap.

### Examples

Basic usage:

```rust
use std::collections::BinaryHeap;
let mut heap = BinaryHeap::new();
heap.push(4);
```

## `with_capacity`

```rust
#[must_use]
pub fn with_capacity(capacity: usize) -> BinaryHeap<T>
```

`impl<T> BinaryHeap<T>`. Stable since 1.0.0.

Creates an empty `BinaryHeap` with at least the specified capacity.

The binary heap will be able to hold at least `capacity` elements without
reallocating. This method is allowed to allocate for more elements than
`capacity`. If `capacity` is zero, the binary heap will not allocate.

### Examples

Basic usage:

```rust
use std::collections::BinaryHeap;
let mut heap = BinaryHeap::with_capacity(10);
heap.push(4);
```

## `Default` for `BinaryHeap<T>`

```rust
impl<T> Default for BinaryHeap<T> {
    fn default() -> BinaryHeap<T>;
}
```

Stable since 1.0.0.

Creates an empty `BinaryHeap<T>`.

Source: [`binary_heap`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/binary_heap/mod.rs#L512).
