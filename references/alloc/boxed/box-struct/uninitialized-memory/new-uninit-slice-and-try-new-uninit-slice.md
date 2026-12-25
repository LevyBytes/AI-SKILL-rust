# `Box`: uninitialized slices with `new_uninit_slice` and `try_new_uninit_slice`

## `new_uninit_slice`

```rust
#[must_use]
pub fn new_uninit_slice(len: usize) -> Box<[MaybeUninit<T>]>
```

`impl<T> Box<[T]>`. Stable since 1.82.0.

Constructs a new boxed slice with uninitialized contents.

### Examples

```rust
let mut values = Box::<[u32]>::new_uninit_slice(3);
// Deferred initialization:
values[0].write(1);
values[1].write(2);
values[2].write(3);
let values = unsafe { values.assume_init() };

assert_eq!(*values, [1, 2, 3])
```

## `try_new_uninit_slice`

```rust
pub fn try_new_uninit_slice(len: usize) -> Result<Box<[MaybeUninit<T>]>, AllocError>
```

`impl<T> Box<[T]>`. Nightly-only: `allocator_ext`.

Constructs a new boxed slice with uninitialized contents. Returns an error if
the allocation fails.

### Examples

```rust
#![feature(allocator_ext)]

let mut values = Box::<[u32]>::try_new_uninit_slice(3)?;
// Deferred initialization:
values[0].write(1);
values[1].write(2);
values[2].write(3);
let values = unsafe { values.assume_init() };

assert_eq!(*values, [1, 2, 3]);
# Ok::<(), std::alloc::AllocError>(())
```

Source: [`boxed.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed.rs#L939).
