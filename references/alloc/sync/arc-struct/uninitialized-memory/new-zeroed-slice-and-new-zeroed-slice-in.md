# `Arc`: zeroed slices with `new_zeroed_slice` and `new_zeroed_slice_in`

## `new_zeroed_slice`

```rust
#[must_use]
pub fn new_zeroed_slice(len: usize) -> Arc<[MaybeUninit<T>]>
```

`impl<T> Arc<[T]>`. Stable since 1.92.0.

Constructs a new atomically reference-counted slice with uninitialized contents, with the memory being
filled with `0` bytes.

See [`MaybeUninit::zeroed`](../../../../core/mem/maybe-uninit-union/zeroed.md) for examples of correct and
incorrect usage of this method.

### Examples

```rust
use std::sync::Arc;

let values = Arc::<[u32]>::new_zeroed_slice(3);
let values = unsafe { values.assume_init() };

assert_eq!(*values, [0, 0, 0])
```

## `new_zeroed_slice_in`

```rust
pub fn new_zeroed_slice_in(len: usize, alloc: A) -> Arc<[MaybeUninit<T>], A>
```

`impl<T, A: Allocator> Arc<[T], A>`. Nightly-only: `allocator_ext`.

Constructs a new atomically reference-counted slice with uninitialized contents, with the memory being
filled with `0` bytes, in the provided allocator.

See [`MaybeUninit::zeroed`](../../../../core/mem/maybe-uninit-union/zeroed.md) for examples of correct and
incorrect usage of this method.

### Examples

```rust
#![feature(allocator_ext)]

use std::sync::Arc;
use std::alloc::System;

let values = Arc::<[u32], _>::new_zeroed_slice_in(3, System);
let values = unsafe { values.assume_init() };

assert_eq!(*values, [0, 0, 0])
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L1354).
