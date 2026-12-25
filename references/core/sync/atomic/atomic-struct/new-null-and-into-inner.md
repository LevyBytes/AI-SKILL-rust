# `AtomicPtr`: creating and unwrapping with `new`, `null` and `into_inner`

## `new` for `Atomic<*mut T>`

```rust
pub const fn new(p: *mut T) -> AtomicPtr<T>
```

`impl<T> Atomic<*mut T>`. Stable since 1.0.0; const since 1.24.0.

Creates a new `AtomicPtr`.

### Examples

```rust
use std::sync::atomic::AtomicPtr;

let ptr = &mut 5;
let atomic_ptr = AtomicPtr::new(ptr);
```

## `null`

```rust
#[must_use]
pub const fn null() -> AtomicPtr<T>
```

`impl<T> Atomic<*mut T>`. Nightly-only: `atomic_ptr_null`.

Creates a new `AtomicPtr` initialized with a null pointer.

### Examples

```rust
#![feature(atomic_ptr_null)]
use std::sync::atomic::{AtomicPtr, Ordering};

let atomic_ptr = AtomicPtr::<()>::null();
assert!(atomic_ptr.load(Ordering::Relaxed).is_null());
```

## `into_inner` for `Atomic<*mut T>`

```rust
pub const fn into_inner(self) -> *mut T
```

`impl<T> Atomic<*mut T>`. Stable since 1.15.0; const since 1.79.0.

Consumes the atomic and returns the contained value.

This is safe because passing `self` by value guarantees that no other threads are
concurrently accessing the atomic data.

### Examples

```rust
use std::sync::atomic::AtomicPtr;

let mut data = 5;
let atomic_ptr = AtomicPtr::new(&mut data);
assert_eq!(unsafe { *atomic_ptr.into_inner() }, 5);
```

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L1593).
