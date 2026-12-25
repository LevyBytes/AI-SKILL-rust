# `Rc`: allocating uninitialized memory with `new_uninit` and `try_new_uninit`

## `new_uninit`

```rust
#[must_use]
pub fn new_uninit() -> Rc<MaybeUninit<T>>
```

`impl<T> Rc<T>`. Stable since 1.82.0.

Constructs a new `Rc` with uninitialized contents.

### Examples

```rust
use std::rc::Rc;

let mut five = Rc::<u32>::new_uninit();

// Deferred initialization:
Rc::get_mut(&mut five).unwrap().write(5);

let five = unsafe { five.assume_init() };

assert_eq!(*five, 5)
```

## `try_new_uninit`

```rust
pub fn try_new_uninit() -> Result<Rc<MaybeUninit<T>>, AllocError>
```

`impl<T> Rc<T>`. Nightly-only: `allocator_ext`.

Constructs a new `Rc` with uninitialized contents, returning an error if the allocation fails

### Examples

```rust
#![feature(allocator_ext)]

use std::rc::Rc;

let mut five = Rc::<u32>::try_new_uninit()?;

// Deferred initialization:
Rc::get_mut(&mut five).unwrap().write(5);

let five = unsafe { five.assume_init() };

assert_eq!(*five, 5);
# Ok::<(), std::alloc::AllocError>(())
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L521).
