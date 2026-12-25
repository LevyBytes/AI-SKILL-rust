# `Box`: zeroed slices from a custom allocator with `new_zeroed_slice_in` and `try_new_zeroed_slice_in`

## `new_zeroed_slice_in`

```rust
#[must_use]
pub fn new_zeroed_slice_in(len: usize, alloc: A) -> Box<[MaybeUninit<T>], A>
```

`impl<T, A: Allocator> Box<[T], A>`. Nightly-only: `allocator_ext`.

Constructs a new boxed slice with uninitialized contents in the provided allocator,
with the memory being filled with `0` bytes.

See [`MaybeUninit::zeroed`](../../../../core/mem/maybe-uninit-union/zeroed.md) for examples of correct and incorrect usage
of this method.

### Examples

```rust
#![feature(allocator_ext)]

use std::alloc::System;

let values = Box::<[u32], _>::new_zeroed_slice_in(3, System);
let values = unsafe { values.assume_init() };

assert_eq!(*values, [0, 0, 0])
```

## `try_new_zeroed_slice_in`

```rust
pub fn try_new_zeroed_slice_in(
    len: usize,
    alloc: A,
) -> Result<Box<[MaybeUninit<T>], A>, AllocError>
```

`impl<T, A: Allocator> Box<[T], A>`. Nightly-only: `allocator_ext`.

Constructs a new boxed slice with uninitialized contents in the provided allocator, with the memory
being filled with `0` bytes. Returns an error if the allocation fails.

See [`MaybeUninit::zeroed`](../../../../core/mem/maybe-uninit-union/zeroed.md) for examples of correct and incorrect usage
of this method.

### Examples

```rust
#![feature(allocator_ext)]

use std::alloc::System;

let values = Box::<[u32], _>::try_new_zeroed_slice_in(3, System)?;
let values = unsafe { values.assume_init() };

assert_eq!(*values, [0, 0, 0]);
# Ok::<(), std::alloc::AllocError>(())
```

Source: [`boxed.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed.rs#L1094).
