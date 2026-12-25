# `Box`: allocating zeroed memory with `new_zeroed` and `try_new_zeroed`

## `new_zeroed`

```rust
#[must_use]
pub fn new_zeroed() -> Box<MaybeUninit<T>>
```

`impl<T> Box<T>`. Stable since 1.92.0.

Constructs a new `Box` with uninitialized contents, with the memory
being filled with `0` bytes.

See [`MaybeUninit::zeroed`](../../../../core/mem/maybe-uninit-union/zeroed.md) for examples of correct and incorrect usage
of this method.

### Examples

```rust
let zero = Box::<u32>::new_zeroed();
let zero = unsafe { zero.assume_init() };

assert_eq!(*zero, 0)
```

## `try_new_zeroed`

```rust
pub fn try_new_zeroed() -> Result<Box<MaybeUninit<T>>, AllocError>
```

`impl<T> Box<T>`. Nightly-only: `allocator_ext`.

Constructs a new `Box` with uninitialized contents, with the memory
being filled with `0` bytes on the heap

See [`MaybeUninit::zeroed`](../../../../core/mem/maybe-uninit-union/zeroed.md) for examples of correct and incorrect usage
of this method.

### Examples

```rust
#![feature(allocator_ext)]

let zero = Box::<u32>::try_new_zeroed()?;
let zero = unsafe { zero.assume_init() };

assert_eq!(*zero, 0);
# Ok::<(), std::alloc::AllocError>(())
```

Source: [`boxed.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed.rs#L357).
