# `Rc`: uninitialized slices with `new_uninit_slice` and `new_uninit_slice_in`

## `new_uninit_slice`

```rust
#[must_use]
pub fn new_uninit_slice(len: usize) -> Rc<[MaybeUninit<T>]>
```

`impl<T> Rc<[T]>`. Stable since 1.82.0.

Constructs a new reference-counted slice with uninitialized contents.

### Examples

```rust
use std::rc::Rc;

let mut values = Rc::<[u32]>::new_uninit_slice(3);

// Deferred initialization:
let data = Rc::get_mut(&mut values).unwrap();
data[0].write(1);
data[1].write(2);
data[2].write(3);

let values = unsafe { values.assume_init() };

assert_eq!(*values, [1, 2, 3])
```

## `new_uninit_slice_in`

```rust
pub fn new_uninit_slice_in(len: usize, alloc: A) -> Rc<[MaybeUninit<T>], A>
```

`impl<T, A: Allocator> Rc<[T], A>`. Nightly-only: `allocator_ext`.

Constructs a new reference-counted slice with uninitialized contents.

### Examples

```rust
#![feature(get_mut_unchecked)]
#![feature(allocator_ext)]

use std::rc::Rc;
use std::alloc::System;

let mut values = Rc::<[u32], _>::new_uninit_slice_in(3, System);

let values = unsafe {
    // Deferred initialization:
    Rc::get_mut_unchecked(&mut values)[0].as_mut_ptr().write(1);
    Rc::get_mut_unchecked(&mut values)[1].as_mut_ptr().write(2);
    Rc::get_mut_unchecked(&mut values)[2].as_mut_ptr().write(3);

    values.assume_init()
};

assert_eq!(*values, [1, 2, 3])
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L1162).
