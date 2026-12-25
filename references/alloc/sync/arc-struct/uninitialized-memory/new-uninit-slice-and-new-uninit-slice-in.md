# `Arc`: uninitialized slices with `new_uninit_slice` and `new_uninit_slice_in`

## `new_uninit_slice`

```rust
#[must_use]
pub fn new_uninit_slice(len: usize) -> Arc<[MaybeUninit<T>]>
```

`impl<T> Arc<[T]>`. Stable since 1.82.0.

Constructs a new atomically reference-counted slice with uninitialized contents.

### Examples

```rust
use std::sync::Arc;

let mut values = Arc::<[u32]>::new_uninit_slice(3);

// Deferred initialization:
let data = Arc::get_mut(&mut values).unwrap();
data[0].write(1);
data[1].write(2);
data[2].write(3);

let values = unsafe { values.assume_init() };

assert_eq!(*values, [1, 2, 3])
```

## `new_uninit_slice_in`

```rust
pub fn new_uninit_slice_in(len: usize, alloc: A) -> Arc<[MaybeUninit<T>], A>
```

`impl<T, A: Allocator> Arc<[T], A>`. Nightly-only: `allocator_ext`.

Constructs a new atomically reference-counted slice with uninitialized contents in the
provided allocator.

### Examples

```rust
#![feature(get_mut_unchecked)]
#![feature(allocator_ext)]

use std::sync::Arc;
use std::alloc::System;

let mut values = Arc::<[u32], _>::new_uninit_slice_in(3, System);

let values = unsafe {
    // Deferred initialization:
    Arc::get_mut_unchecked(&mut values)[0].as_mut_ptr().write(1);
    Arc::get_mut_unchecked(&mut values)[1].as_mut_ptr().write(2);
    Arc::get_mut_unchecked(&mut values)[2].as_mut_ptr().write(3);

    values.assume_init()
};

assert_eq!(*values, [1, 2, 3])
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L1327).
