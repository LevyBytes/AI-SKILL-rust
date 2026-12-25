# `Box`: zeroed slices with `new_zeroed_slice` and `try_new_zeroed_slice`

## `new_zeroed_slice`

```rust
#[must_use]
pub fn new_zeroed_slice(len: usize) -> Box<[MaybeUninit<T>]>
```

`impl<T> Box<[T]>`. Stable since 1.92.0.

Constructs a new boxed slice with uninitialized contents, with the memory
being filled with `0` bytes.

See [`MaybeUninit::zeroed`](../../../../core/mem/maybe-uninit-union/zeroed.md) for examples of correct and incorrect usage
of this method.

### Examples

```rust
let values = Box::<[u32]>::new_zeroed_slice(3);
let values = unsafe { values.assume_init() };

assert_eq!(*values, [0, 0, 0])
```

## `try_new_zeroed_slice`

```rust
pub fn try_new_zeroed_slice(len: usize) -> Result<Box<[MaybeUninit<T>]>, AllocError>
```

`impl<T> Box<[T]>`. Nightly-only: `allocator_ext`.

Constructs a new boxed slice with uninitialized contents, with the memory
being filled with `0` bytes. Returns an error if the allocation fails.

See [`MaybeUninit::zeroed`](../../../../core/mem/maybe-uninit-union/zeroed.md) for examples of correct and incorrect usage
of this method.

### Examples

```rust
#![feature(allocator_ext)]

let values = Box::<[u32]>::try_new_zeroed_slice(3)?;
let values = unsafe { values.assume_init() };

assert_eq!(*values, [0, 0, 0]);
# Ok::<(), std::alloc::AllocError>(())
```

Source: [`boxed.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed.rs#L963).
