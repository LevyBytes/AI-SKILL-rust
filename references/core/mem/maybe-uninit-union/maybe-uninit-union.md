# `std::mem::MaybeUninit` union, with a first example

## `std::mem::MaybeUninit` union

```rust
#[repr(transparent)]
pub union MaybeUninit<T> { /* private fields */ }
```

`std::mem::MaybeUninit`, also `core::mem::MaybeUninit`.

Stable since 1.36.0.

A wrapper type to construct uninitialized instances of `T`.

## Examples

`MaybeUninit<T>` serves to enable unsafe code to deal with uninitialized data.
It is a signal to the compiler indicating that the data here might *not*
be initialized:

```rust
use std::mem::MaybeUninit;

// Create an explicitly uninitialized reference. The compiler knows that data inside
// a `MaybeUninit<T>` may be invalid, and hence this is not UB:
let mut x = MaybeUninit::<&i32>::uninit();
// Set it to a valid value.
x.write(&0);
// Extract the initialized data -- this is only allowed *after* properly
// initializing `x`!
let x = unsafe { x.assume_init() };
```

The compiler then knows to not make any incorrect assumptions or optimizations on this code.

You can think of `MaybeUninit<T>` as being a bit like `Option<T>` but without
any of the run-time tracking and without any of the safety checks.

Source: [`maybe_uninit.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/maybe_uninit.rs#L355).
