# `NonNull`: `new` and `new_unchecked`

## `new_unchecked`

```rust
pub const unsafe fn new_unchecked(ptr: *mut T) -> Self
```

`impl<T: PointeeSized> NonNull<T>`. Stable since 1.25.0; const since 1.25.0.

Creates a new `NonNull`.

Note that if you have an `&mut`, you can use the safe [`from_mut`](from-references.md#from_mut) instead.

### Safety

`ptr` must be non-null.

### Examples

```rust
use std::ptr::NonNull;

let mut x = 0u32;
let ptr = unsafe { NonNull::new_unchecked(&mut x as *mut _) };
```

*Incorrect* usage of this function:

```rust,no_run
use std::ptr::NonNull;

// NEVER DO THAT!!! This is undefined behavior. ⚠️
let ptr = unsafe { NonNull::<u32>::new_unchecked(std::ptr::null_mut()) };
```

## `new`

```rust
pub const fn new(ptr: *mut T) -> Option<Self>
```

`impl<T: PointeeSized> NonNull<T>`. Stable since 1.25.0; const since 1.85.0.

Creates a new `NonNull` if `ptr` is non-null.

Note that if you have an `&mut`, you can use [`from_mut`](from-references.md#from_mut) instead to avoid the `Option`.

### Panics during const evaluation

This method will panic during const evaluation if the pointer cannot be
determined to be null or not. See [`is_null`](../../primitive-types/pointer-type/null-and-references/is-null.md) for more information.

### Examples

```rust
use std::ptr::NonNull;

let mut x = 0u32;
let ptr = NonNull::<u32>::new(&mut x as *mut _).expect("pointer should not be null");

if let Some(ptr) = NonNull::<u32>::new(std::ptr::null_mut()) {
    unreachable!();
}
```

Source: [`non_null.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/non_null.rs#L239).
