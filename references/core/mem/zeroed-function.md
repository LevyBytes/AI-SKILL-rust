# `std::mem::zeroed` function

```rust
#[must_use]
pub const unsafe fn zeroed<T>() -> T
```

`std::mem::zeroed`, also `core::mem::zeroed`. Stable since 1.0.0; const since 1.75.0.

Returns the value of type `T` represented by the all-zero byte-pattern.

This means that, for example, the padding byte in `(u8, u16)` is not
necessarily zeroed.

This has the same effect as [`MaybeUninit::zeroed().assume_init()`](maybe-uninit-union/zeroed.md).
It is useful for FFI sometimes, but should generally be avoided.

## Safety

The all-zero byte-pattern must represent a valid value of type `T`.
For example, it is not valid for reference types (`&T`, `&mut T`) or function
pointers. Using `zeroed` on such types causes immediate [undefined behavior](../../language/unsafety/behavior-considered-undefined.md)
because [the Rust compiler assumes](maybe-uninit-union/initialization-invariant.md#initialization-invariant) that there always is a valid value in a
variable it considers initialized.

## Examples

Correct usage of this function: initializing an integer with zero.

```rust
use std::mem;

let x: i32 = unsafe { mem::zeroed() };
assert_eq!(0, x);
```

*Incorrect* usage of this function: initializing a reference with zero.

```rust,no_run
# #![allow(invalid_value)]
use std::mem;

let _x: &i32 = unsafe { mem::zeroed() }; // Undefined behavior!
let _y: fn() = unsafe { mem::zeroed() }; // And again!
```

Source: [`mem`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/mod.rs#L757).
