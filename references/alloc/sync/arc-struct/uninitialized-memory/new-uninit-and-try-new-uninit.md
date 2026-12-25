# `Arc`: allocating uninitialized memory with `new_uninit` and `try_new_uninit`

## `new_uninit`

```rust
#[must_use]
pub fn new_uninit() -> Arc<MaybeUninit<T>>
```

`impl<T> Arc<T>`. Stable since 1.82.0.

Constructs a new `Arc` with uninitialized contents.

### Examples

```rust
use std::sync::Arc;

let mut five = Arc::<u32>::new_uninit();

// Deferred initialization:
Arc::get_mut(&mut five).unwrap().write(5);

let five = unsafe { five.assume_init() };

assert_eq!(*five, 5)
```

## `try_new_uninit`

```rust
pub fn try_new_uninit() -> Result<Arc<MaybeUninit<T>>, AllocError>
```

`impl<T> Arc<T>`. Nightly-only: `allocator_ext`.

Constructs a new `Arc` with uninitialized contents, returning an error
if allocation fails.

### Examples

```rust
#![feature(allocator_ext)]

use std::sync::Arc;

let mut five = Arc::<u32>::try_new_uninit()?;

// Deferred initialization:
Arc::get_mut(&mut five).unwrap().write(5);

let five = unsafe { five.assume_init() };

assert_eq!(*five, 5);
# Ok::<(), std::alloc::AllocError>(())
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L537).
