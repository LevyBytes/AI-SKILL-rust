# `Box`: uninitialized slices from a custom allocator with `new_uninit_slice_in` and `try_new_uninit_slice_in`

## `new_uninit_slice_in`

```rust
#[must_use]
pub fn new_uninit_slice_in(len: usize, alloc: A) -> Box<[MaybeUninit<T>], A>
```

`impl<T, A: Allocator> Box<[T], A>`. Nightly-only: `allocator_ext`.

Constructs a new boxed slice with uninitialized contents in the provided allocator.

### Examples

```rust
#![feature(allocator_ext)]

use std::alloc::System;

let mut values = Box::<[u32], _>::new_uninit_slice_in(3, System);
// Deferred initialization:
values[0].write(1);
values[1].write(2);
values[2].write(3);
let values = unsafe { values.assume_init() };

assert_eq!(*values, [1, 2, 3])
```

## `try_new_uninit_slice_in`

```rust
pub fn try_new_uninit_slice_in(
    len: usize,
    alloc: A,
) -> Result<Box<[MaybeUninit<T>], A>, AllocError>
```

`impl<T, A: Allocator> Box<[T], A>`. Nightly-only: `allocator_ext`.

Constructs a new boxed slice with uninitialized contents in the provided allocator. Returns an error if
the allocation fails.

### Examples

```rust
#![feature(allocator_ext)]

use std::alloc::System;

let mut values = Box::<[u32], _>::try_new_uninit_slice_in(3, System)?;
// Deferred initialization:
values[0].write(1);
values[1].write(2);
values[2].write(3);
let values = unsafe { values.assume_init() };

assert_eq!(*values, [1, 2, 3]);
# Ok::<(), std::alloc::AllocError>(())
```

Source: [`boxed.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed.rs#L1066).
