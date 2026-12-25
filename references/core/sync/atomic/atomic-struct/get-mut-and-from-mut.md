# `AtomicPtr`: switching between atomic and plain access with `get_mut` and `from_mut`

## `get_mut` for `Atomic<*mut T>`

```rust
pub fn get_mut(&mut self) -> &mut *mut T
```

`impl<T> Atomic<*mut T>`. Stable since 1.15.0; const is nightly-only: `const_atomic`.

Returns a mutable reference to the underlying pointer.

This is safe because the mutable reference guarantees that no other threads are
concurrently accessing the atomic data.

### Examples

```rust
use std::sync::atomic::{AtomicPtr, Ordering};

let mut data = 10;
let mut atomic_ptr = AtomicPtr::new(&mut data);
let mut other_data = 5;
*atomic_ptr.get_mut() = &mut other_data;
assert_eq!(unsafe { *atomic_ptr.load(Ordering::SeqCst) }, 5);
```

## `from_mut` for `Atomic<*mut T>`

```rust
pub fn from_mut(v: &mut *mut T) -> &mut Self
```

`impl<T> Atomic<*mut T>`. Stable since 1.98.0; const is nightly-only: `const_atomic`.

Gets atomic access to a pointer.

**Note:** This function is only available on targets where `AtomicPtr<T>` has the same alignment as `*const T`

### Examples

```rust
use std::sync::atomic::{AtomicPtr, Ordering};

let mut data = 123;
let mut some_ptr = &mut data as *mut i32;
let a = AtomicPtr::from_mut(&mut some_ptr);
let mut other_data = 456;
a.store(&mut other_data, Ordering::Relaxed);
assert_eq!(unsafe { *some_ptr }, 456);
```

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L1693).
