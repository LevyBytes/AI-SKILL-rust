# `Rc`: allocating zeroed memory with `new_zeroed` and `try_new_zeroed`

## `new_zeroed`

```rust
#[must_use]
pub fn new_zeroed() -> Rc<MaybeUninit<T>>
```

`impl<T> Rc<T>`. Stable since 1.92.0.

Constructs a new `Rc` with uninitialized contents, with the memory
being filled with `0` bytes.

See [`MaybeUninit::zeroed`](../../../../core/mem/maybe-uninit-union/zeroed.md) for examples of correct and
incorrect usage of this method.

### Examples

```rust
use std::rc::Rc;

let zero = Rc::<u32>::new_zeroed();
let zero = unsafe { zero.assume_init() };

assert_eq!(*zero, 0)
```

## `try_new_zeroed`

```rust
pub fn try_new_zeroed() -> Result<Rc<MaybeUninit<T>>, AllocError>
```

`impl<T> Rc<T>`. Nightly-only: `allocator_ext`.

Constructs a new `Rc` with uninitialized contents, with the memory
being filled with `0` bytes, returning an error if the allocation fails

See [`MaybeUninit::zeroed`](../../../../core/mem/maybe-uninit-union/zeroed.md) for examples of correct and
incorrect usage of this method.

### Examples

```rust
#![feature(allocator_ext)]

use std::rc::Rc;

let zero = Rc::<u32>::try_new_zeroed()?;
let zero = unsafe { zero.assume_init() };

assert_eq!(*zero, 0);
# Ok::<(), std::alloc::AllocError>(())
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L553).
