# `Arc`: allocating zeroed memory with `new_zeroed` and `try_new_zeroed`

## `new_zeroed`

```rust
#[must_use]
pub fn new_zeroed() -> Arc<MaybeUninit<T>>
```

`impl<T> Arc<T>`. Stable since 1.92.0.

Constructs a new `Arc` with uninitialized contents, with the memory
being filled with `0` bytes.

See [`MaybeUninit::zeroed`](../../../../core/mem/maybe-uninit-union/zeroed.md) for examples of correct and incorrect usage
of this method.

### Examples

```rust
use std::sync::Arc;

let zero = Arc::<u32>::new_zeroed();
let zero = unsafe { zero.assume_init() };

assert_eq!(*zero, 0)
```

## `try_new_zeroed`

```rust
pub fn try_new_zeroed() -> Result<Arc<MaybeUninit<T>>, AllocError>
```

`impl<T> Arc<T>`. Nightly-only: `allocator_ext`.

Constructs a new `Arc` with uninitialized contents, with the memory
being filled with `0` bytes, returning an error if allocation fails.

See [`MaybeUninit::zeroed`](../../../../core/mem/maybe-uninit-union/zeroed.md) for examples of correct and incorrect usage
of this method.

### Examples

```rust
#![feature( allocator_ext)]

use std::sync::Arc;

let zero = Arc::<u32>::try_new_zeroed()?;
let zero = unsafe { zero.assume_init() };

assert_eq!(*zero, 0);
# Ok::<(), std::alloc::AllocError>(())
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L570).
