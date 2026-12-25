# `MaybeUninit`: `as_ptr` and `as_mut_ptr`

## `as_ptr`

```rust
pub const fn as_ptr(&self) -> *const T
```

`impl<T> MaybeUninit<T>`. Stable since 1.36.0; const since 1.59.0.

Gets a pointer to the contained value. Reading from this pointer or turning it
into a reference is undefined behavior unless the `MaybeUninit<T>` is initialized.
Writing to memory that this pointer (non-transitively) points to is undefined behavior
(except inside an `UnsafeCell<T>`).

### Examples

Correct usage of this method:

```rust
use std::mem::MaybeUninit;

let mut x = MaybeUninit::<Vec<u32>>::uninit();
x.write(vec![0, 1, 2]);
// Create a reference into the `MaybeUninit<T>`. This is okay because we initialized it.
let x_vec = unsafe { &*x.as_ptr() };
assert_eq!(x_vec.len(), 3);
# // Prevent leaks for Miri
# unsafe { MaybeUninit::assume_init_drop(&mut x); }
```

*Incorrect* usage of this method:

```rust,no_run
use std::mem::MaybeUninit;

let x = MaybeUninit::<Vec<u32>>::uninit();
let x_vec = unsafe { &*x.as_ptr() };
// We have created a reference to an uninitialized vector! This is undefined behavior. ⚠️
```

(Notice that the rules around references to uninitialized data are not finalized yet, but
until they are, it is advisable to avoid them.)

## `as_mut_ptr`

```rust
pub const fn as_mut_ptr(&mut self) -> *mut T
```

`impl<T> MaybeUninit<T>`. Stable since 1.36.0; const since 1.83.0.

Gets a mutable pointer to the contained value. Reading from this pointer or turning it
into a reference is undefined behavior unless the `MaybeUninit<T>` is initialized.

### Examples

Correct usage of this method:

```rust
use std::mem::MaybeUninit;

let mut x = MaybeUninit::<Vec<u32>>::uninit();
x.write(vec![0, 1, 2]);
// Create a reference into the `MaybeUninit<Vec<u32>>`.
// This is okay because we initialized it.
let x_vec = unsafe { &mut *x.as_mut_ptr() };
x_vec.push(3);
assert_eq!(x_vec.len(), 4);
# // Prevent leaks for Miri
# unsafe { MaybeUninit::assume_init_drop(&mut x); }
```

*Incorrect* usage of this method:

```rust,no_run
use std::mem::MaybeUninit;

let mut x = MaybeUninit::<Vec<u32>>::uninit();
let x_vec = unsafe { &mut *x.as_mut_ptr() };
// We have created a reference to an uninitialized vector! This is undefined behavior. ⚠️
```

(Notice that the rules around references to uninitialized data are not finalized yet, but
until they are, it is advisable to avoid them.)

Source: [`maybe_uninit.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/maybe_uninit.rs#L617).
