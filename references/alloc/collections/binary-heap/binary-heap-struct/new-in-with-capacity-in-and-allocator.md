# `BinaryHeap`: using a custom allocator with `new_in`, `with_capacity_in` and `allocator`

## `new_in`

```rust
#[must_use]
pub const fn new_in(alloc: A) -> BinaryHeap<T, A>
```

`impl<T, A: Allocator> BinaryHeap<T, A>`. Nightly-only: `allocator_ext`; const is nightly-only: `allocator_ext`.

Creates an empty `BinaryHeap` as a max-heap, using `A` as allocator.

### Examples

Basic usage:

```rust
#![feature(allocator_ext)]

use std::alloc::System;
use std::collections::BinaryHeap;

let heap : BinaryHeap<i32, System> = BinaryHeap::new_in(System);
```

## `with_capacity_in`

```rust
#[must_use]
pub fn with_capacity_in(capacity: usize, alloc: A) -> BinaryHeap<T, A>
```

`impl<T, A: Allocator> BinaryHeap<T, A>`. Nightly-only: `allocator_ext`.

Creates an empty `BinaryHeap` with at least the specified capacity, using `A` as allocator.

The binary heap will be able to hold at least `capacity` elements without
reallocating. This method is allowed to allocate for more elements than
`capacity`. If `capacity` is zero, the binary heap will not allocate.

### Examples

Basic usage:

```rust
#![feature(allocator_ext)]

use std::alloc::System;
use std::collections::BinaryHeap;

let heap: BinaryHeap<i32, System> = BinaryHeap::with_capacity_in(10, System);
```

## `allocator`

```rust
pub fn allocator(&self) -> &A
```

`impl<T, A: Allocator> BinaryHeap<T, A>`. Nightly-only: `allocator_ext`.

Returns a reference to the underlying allocator.

Source: [`binary_heap`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/binary_heap/mod.rs#L556).
