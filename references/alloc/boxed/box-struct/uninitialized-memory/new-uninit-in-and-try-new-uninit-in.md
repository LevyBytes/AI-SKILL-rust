# `Box`: uninitialized memory from a custom allocator with `new_uninit_in` and `try_new_uninit_in`

## `new_uninit_in`

```rust
#[must_use]
pub fn new_uninit_in(alloc: A) -> Box<MaybeUninit<T>, A>
```

`impl<T, A: Allocator> Box<T, A>`. Nightly-only: `allocator_ext`.

Constructs a new box with uninitialized contents in the provided allocator.

### Examples

```rust
#![feature(allocator_ext)]

use std::alloc::System;

let mut five = Box::<u32, _>::new_uninit_in(System);
// Deferred initialization:
five.write(5);
let five = unsafe { five.assume_init() };

assert_eq!(*five, 5)
```

## `try_new_uninit_in`

```rust
pub fn try_new_uninit_in(alloc: A) -> Result<Box<MaybeUninit<T>, A>, AllocError>
```

`impl<T, A: Allocator> Box<T, A>`. Nightly-only: `allocator_ext`.

Constructs a new box with uninitialized contents in the provided allocator,
returning an error if the allocation fails

### Examples

```rust
#![feature(allocator_ext)]

use std::alloc::System;

let mut five = Box::<u32, _>::try_new_uninit_in(System)?;
// Deferred initialization:
five.write(5);
let five = unsafe { five.assume_init() };

assert_eq!(*five, 5);
# Ok::<(), std::alloc::AllocError>(())
```

Source: [`boxed.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed.rs#L518).
