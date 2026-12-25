# `Box`: allocating uninitialized memory with `new_uninit` and `try_new_uninit`

## `new_uninit`

```rust
#[must_use]
pub fn new_uninit() -> Box<MaybeUninit<T>>
```

`impl<T> Box<T>`. Stable since 1.82.0; const is nightly-only: `const_heap`.

Constructs a new box with uninitialized contents.

### Examples

```rust
let mut five = Box::<u32>::new_uninit();
// Deferred initialization:
five.write(5);
let five = unsafe { five.assume_init() };

assert_eq!(*five, 5)
```

## `try_new_uninit`

```rust
pub fn try_new_uninit() -> Result<Box<MaybeUninit<T>>, AllocError>
```

`impl<T> Box<T>`. Nightly-only: `allocator_ext`.

Constructs a new box with uninitialized contents on the heap,
returning an error if the allocation fails

### Examples

```rust
#![feature(allocator_ext)]

let mut five = Box::<u32>::try_new_uninit()?;
// Deferred initialization:
five.write(5);
let five = unsafe { five.assume_init() };

assert_eq!(*five, 5);
# Ok::<(), std::alloc::AllocError>(())
```

Source: [`boxed.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed.rs#L328).
