# `std::ffi::VaList` struct

`std::ffi::VaList`, also `core::ffi::VaList`.

```rust
#[repr(transparent)]
pub struct VaList<'a> { /* private fields */ }
```

Stable since 1.99.0.

A variable argument list, ABI-compatible with `va_list` in C.

This type is created in c-variadic functions when `...` is desugared. A `VaList`
is automatically initialized (equivalent to calling `va_start` in C).

```rust
use std::ffi::VaList;

/// # Safety
/// Must be passed at least `count` arguments of type `i32`.
unsafe extern "C" fn my_func(count: u32, ap: ...) -> i32 {
    unsafe { vmy_func(count, ap) }
}

/// # Safety
/// Must be passed at least `count` arguments of type `i32`.
unsafe fn vmy_func(count: u32, mut ap: VaList<'_>) -> i32 {
    let mut sum = 0;
    for _ in 0..count {
        sum += unsafe { ap.next_arg::<i32>() };
    }
    sum
}

assert_eq!(unsafe { my_func(1, 42i32) }, 42);
assert_eq!(unsafe { my_func(3, 42i32, -7i32, 20i32) }, 55);
```

The [`VaList::next_arg`](next-arg.md) method reads the next argument from the variable argument list,
and is equivalent to C `va_arg`.

Cloning a `VaList` performs the equivalent of C `va_copy`, producing an independent cursor
that arguments can be read from without affecting the original. Dropping a `VaList` performs
the equivalent of C `va_end`.

A `VaList` can be used across an FFI boundary, and fully matches the platform's `va_list` in
terms of layout and ABI.

## Trait implementations

```rust
impl Debug for VaList<'_>
impl<'f> Clone for VaList<'f>
impl<'f> Drop for VaList<'f>
```

Source: [`va_list.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ffi/va_list.rs#L222).
