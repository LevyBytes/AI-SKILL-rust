# `MaybeUninit`: `assume_init_ref` and `assume_init_mut`

## `assume_init_ref`

```rust
pub const unsafe fn assume_init_ref(&self) -> &T
```

`impl<T> MaybeUninit<T>`. Stable since 1.55.0; const since 1.59.0.

Gets a shared reference to the contained value.

This can be useful when we want to access a `MaybeUninit` that has been
initialized but don't have ownership of the `MaybeUninit` (preventing the use
of `.assume_init()`).

### Safety

Calling this when the content is not yet fully initialized causes undefined
behavior: it is up to the caller to guarantee that the `MaybeUninit<T>` really
is in an initialized state.

### Examples

##### Correct usage of this method:

```rust
use std::mem::MaybeUninit;

let mut x = MaybeUninit::<Vec<u32>>::uninit();
# let mut x_mu = x;
# let mut x = &mut x_mu;
// Initialize `x`:
x.write(vec![1, 2, 3]);
// Now that our `MaybeUninit<_>` is known to be initialized, it is okay to
// create a shared reference to it:
let x: &Vec<u32> = unsafe {
    // SAFETY: `x` has been initialized.
    x.assume_init_ref()
};
assert_eq!(x, &vec![1, 2, 3]);
# // Prevent leaks for Miri
# unsafe { MaybeUninit::assume_init_drop(&mut x_mu); }
```

##### *Incorrect* usages of this method:

```rust,no_run
use std::mem::MaybeUninit;

let x = MaybeUninit::<Vec<u32>>::uninit();
let x_vec: &Vec<u32> = unsafe { x.assume_init_ref() };
// We have created a reference to an uninitialized vector! This is undefined behavior. ⚠️
```

```rust,no_run
use std::{cell::Cell, mem::MaybeUninit};

let b = MaybeUninit::<Cell<bool>>::uninit();
// Initialize the `MaybeUninit` using `Cell::set`:
unsafe {
    b.assume_init_ref().set(true);
    //^^^^^^^^^^^^^^^ Reference to an uninitialized `Cell<bool>`: UB!
}
```

## `MaybeUninit::assume_init_mut`

```rust
pub const unsafe fn assume_init_mut(&mut self) -> &mut T
```

`impl<T> MaybeUninit<T>`. Stable since 1.55.0; const since 1.84.0.

Gets a mutable (unique) reference to the contained value.

This can be useful when we want to access a `MaybeUninit` that has been
initialized but don't have ownership of the `MaybeUninit` (preventing the use
of `.assume_init()`).

### Safety

Calling this when the content is not yet fully initialized causes undefined
behavior: it is up to the caller to guarantee that the `MaybeUninit<T>` really
is in an initialized state. For instance, `.assume_init_mut()` cannot be used to
initialize a `MaybeUninit`.

Source: [`maybe_uninit.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/maybe_uninit.rs#L894).
