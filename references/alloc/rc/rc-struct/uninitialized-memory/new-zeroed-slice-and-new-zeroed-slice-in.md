# `Rc`: zeroed slices with `new_zeroed_slice` and `new_zeroed_slice_in`

## `new_zeroed_slice`

```rust
#[must_use]
pub fn new_zeroed_slice(len: usize) -> Rc<[MaybeUninit<T>]>
```

`impl<T> Rc<[T]>`. Stable since 1.92.0.

Constructs a new reference-counted slice with uninitialized contents, with the memory being
filled with `0` bytes.

See [`MaybeUninit::zeroed`](../../../../core/mem/maybe-uninit-union/zeroed.md) for examples of correct and
incorrect usage of this method.

### Examples

```rust
use std::rc::Rc;

let values = Rc::<[u32]>::new_zeroed_slice(3);
let values = unsafe { values.assume_init() };

assert_eq!(*values, [0, 0, 0])
```

## `new_zeroed_slice_in`

```rust
pub fn new_zeroed_slice_in(len: usize, alloc: A) -> Rc<[MaybeUninit<T>], A>
```

`impl<T, A: Allocator> Rc<[T], A>`. Nightly-only: `allocator_ext`.

Constructs a new reference-counted slice with uninitialized contents, with the memory being
filled with `0` bytes.

See [`MaybeUninit::zeroed`](../../../../core/mem/maybe-uninit-union/zeroed.md) for examples of correct and
incorrect usage of this method.

### Examples

```rust
#![feature(allocator_ext)]

use std::rc::Rc;
use std::alloc::System;

let values = Rc::<[u32], _>::new_zeroed_slice_in(3, System);
let values = unsafe { values.assume_init() };

assert_eq!(*values, [0, 0, 0])
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L1188).
