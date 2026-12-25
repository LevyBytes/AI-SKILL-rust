# `AtomicBool`: atomic access through a raw pointer with `from_ptr` and `from_ptr_raw`

## `from_ptr`

```rust
pub const unsafe fn from_ptr<'a>(ptr: *mut bool) -> &'a AtomicBool
```

`impl Atomic<bool>`. Stable since 1.75.0; const since 1.84.0.

Creates a new `AtomicBool` from a pointer.

### Examples

```rust
use std::sync::atomic::{self, AtomicBool};

// Get a pointer to an allocated value
let ptr: *mut bool = Box::into_raw(Box::new(false));

assert!(ptr.cast::<AtomicBool>().is_aligned());

{
    // Create an atomic view of the allocated value
    let atomic = unsafe { AtomicBool::from_ptr(ptr) };

    // Use `atomic` for atomic operations, possibly share it with other threads
    atomic.store(true, atomic::Ordering::Relaxed);
}

// It's ok to non-atomically access the value behind `ptr`,
// since the reference to the atomic ended its lifetime in the block above
assert_eq!(unsafe { *ptr }, true);

// Deallocate the value
unsafe { drop(Box::from_raw(ptr)) }
```

### Safety

* `ptr` must be aligned to `align_of::<AtomicBool>()` (note that this is always true, since
  `align_of::<AtomicBool>() == 1`).
* `ptr` must be [valid](../../../../ptr/ptr-module-validity-and-alignment.md#safety) for both reads and writes for the whole lifetime `'a`.
* You must adhere to the [Memory model for atomic accesses](../../memory-model-for-atomic-accesses.md#memory-model-for-atomic-accesses). In particular, it is not
  allowed to mix conflicting atomic and non-atomic accesses, or atomic accesses of different
  sizes, without synchronization.

## `from_ptr_raw`

```rust
pub const fn from_ptr_raw(ptr: *mut bool) -> *const AtomicBool
```

`impl Atomic<bool>`. Nightly-only: `atomic_volatile`.

Creates a new pointer to `AtomicBool` from a pointer.

This is useful if you want to do volatile atomic accesses, and thus avoid creating
a reference to the destination.

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L603).
