# Atomic integers: `from_ptr`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

## `from_ptr`

```rust
pub const unsafe fn from_ptr<'a>(ptr: *mut i64) -> &'a AtomicI64
```

`impl Atomic<i64>`. Stable since 1.75.0; const since 1.84.0.

Creates a new reference to an atomic integer from a pointer.

### Examples

For `i8`, `i16`, `i32`, `i64`, `isize`, `u8`, `u16`, `u32`, `u64` and `usize`:

```rust
use std::sync::atomic::{self, AtomicI64};

// Get a pointer to an allocated value
let ptr: *mut i64 = Box::into_raw(Box::new(0));

assert!(ptr.cast::<AtomicI64>().is_aligned());

{
    // Create an atomic view of the allocated value
    let atomic = unsafe {AtomicI64::from_ptr(ptr) };

    // Use `atomic` for atomic operations, possibly share it with other threads
    atomic.store(1, atomic::Ordering::Relaxed);
}

// It's ok to non-atomically access the value behind `ptr`,
// since the reference to the atomic ended its lifetime in the block above
assert_eq!(unsafe { *ptr }, 1);

// Deallocate the value
unsafe { drop(Box::from_raw(ptr)) }
```

For `i128` and `u128`:

```rust
#![feature(integer_atomics)]

use std::sync::atomic::{self, AtomicI128};

// Get a pointer to an allocated value
let ptr: *mut i128 = Box::into_raw(Box::new(0));

assert!(ptr.cast::<AtomicI128>().is_aligned());

{
    // Create an atomic view of the allocated value
    let atomic = unsafe {AtomicI128::from_ptr(ptr) };

    // Use `atomic` for atomic operations, possibly share it with other threads
    atomic.store(1, atomic::Ordering::Relaxed);
}

// It's ok to non-atomically access the value behind `ptr`,
// since the reference to the atomic ended its lifetime in the block above
assert_eq!(unsafe { *ptr }, 1);

// Deallocate the value
unsafe { drop(Box::from_raw(ptr)) }
```

### Safety

For `i8` and `u8`:

* `ptr` must be aligned to
  `align_of::<AtomicI8>()`
  (note that this is always true, since `align_of::<AtomicI8>() == 1`).
* `ptr` must be [valid](../../../../ptr/ptr-module-validity-and-alignment.md#safety) for both reads and writes for the whole lifetime `'a`.
* You must adhere to the [Memory model for atomic accesses](../../memory-model-for-atomic-accesses.md#memory-model-for-atomic-accesses). In particular, it is not
  allowed to mix conflicting atomic and non-atomic accesses, or atomic accesses of different
  sizes, without synchronization.

For `i16`, `i32`, `i64`, `i128`, `isize`, `u16`, `u32`, `u64`, `u128` and `usize`:

* `ptr` must be aligned to
  `align_of::<AtomicI64>()`
  (note that on some platforms this can be bigger than `align_of::<i64>()`).
* `ptr` must be [valid](../../../../ptr/ptr-module-validity-and-alignment.md#safety) for both reads and writes for the whole lifetime `'a`.
* You must adhere to the [Memory model for atomic accesses](../../memory-model-for-atomic-accesses.md#memory-model-for-atomic-accesses). In particular, it is not
  allowed to mix conflicting atomic and non-atomic accesses, or atomic accesses of different
  sizes, without synchronization.

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L4021).
