# `Rc`: zeroed memory from a custom allocator with `new_zeroed_in` and `try_new_zeroed_in`

## `new_zeroed_in`

```rust
pub fn new_zeroed_in(alloc: A) -> Rc<MaybeUninit<T>, A>
```

`impl<T, A: Allocator> Rc<T, A>`. Nightly-only: `allocator_ext`.

Constructs a new `Rc` with uninitialized contents, with the memory
being filled with `0` bytes, in the provided allocator.

See [`MaybeUninit::zeroed`](../../../../core/mem/maybe-uninit-union/zeroed.md) for examples of correct and
incorrect usage of this method.

### Examples

```rust
#![feature(allocator_ext)]

use std::rc::Rc;
use std::alloc::System;

let zero = Rc::<u32, _>::new_zeroed_in(System);
let zero = unsafe { zero.assume_init() };

assert_eq!(*zero, 0)
```

## `try_new_zeroed_in`

```rust
pub fn try_new_zeroed_in(alloc: A) -> Result<Rc<MaybeUninit<T>, A>, AllocError>
```

`impl<T, A: Allocator> Rc<T, A>`. Nightly-only: `allocator_ext`.

Constructs a new `Rc` with uninitialized contents, with the memory
being filled with `0` bytes, in the provided allocator, returning an error if the allocation
fails

See [`MaybeUninit::zeroed`](../../../../core/mem/maybe-uninit-union/zeroed.md) for examples of correct and
incorrect usage of this method.

### Examples

```rust
#![feature(allocator_ext)]

use std::rc::Rc;
use std::alloc::System;

let zero = Rc::<u32, _>::try_new_zeroed_in(System)?;
let zero = unsafe { zero.assume_init() };

assert_eq!(*zero, 0);
# Ok::<(), std::alloc::AllocError>(())
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L752).
