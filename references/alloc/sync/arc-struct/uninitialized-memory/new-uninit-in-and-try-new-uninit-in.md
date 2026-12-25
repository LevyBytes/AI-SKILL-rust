# `Arc`: uninitialized memory from a custom allocator with `new_uninit_in` and `try_new_uninit_in`

## `new_uninit_in`

```rust
pub fn new_uninit_in(alloc: A) -> Arc<MaybeUninit<T>, A>
```

`impl<T, A: Allocator> Arc<T, A>`. Nightly-only: `allocator_ext`.

Constructs a new `Arc` with uninitialized contents in the provided allocator.

### Examples

```rust
#![feature(get_mut_unchecked)]
#![feature(allocator_ext)]

use std::sync::Arc;
use std::alloc::System;

let mut five = Arc::<u32, _>::new_uninit_in(System);

let five = unsafe {
    // Deferred initialization:
    Arc::get_mut_unchecked(&mut five).as_mut_ptr().write(5);

    five.assume_init()
};

assert_eq!(*five, 5)
```

## `try_new_uninit_in`

```rust
pub fn try_new_uninit_in(alloc: A) -> Result<Arc<MaybeUninit<T>, A>, AllocError>
```

`impl<T, A: Allocator> Arc<T, A>`. Nightly-only: `allocator_ext`.

Constructs a new `Arc` with uninitialized contents, in the provided allocator, returning an
error if allocation fails.

### Examples

```rust
#![feature(allocator_ext)]
#![feature(get_mut_unchecked)]

use std::sync::Arc;
use std::alloc::System;

let mut five = Arc::<u32, _>::try_new_uninit_in(System)?;

let five = unsafe {
    // Deferred initialization:
    Arc::get_mut_unchecked(&mut five).as_mut_ptr().write(5);

    five.assume_init()
};

assert_eq!(*five, 5);
# Ok::<(), std::alloc::AllocError>(())
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L747).
