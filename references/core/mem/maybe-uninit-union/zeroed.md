# `MaybeUninit`: `zeroed`

```rust
#[must_use]
pub const fn zeroed() -> MaybeUninit<T>
```

`impl<T> MaybeUninit<T>`. Stable since 1.36.0; const since 1.75.0.

Creates a new `MaybeUninit<T>` in an uninitialized state, with the memory being
filled with `0` bytes. It depends on `T` whether that already makes for
proper initialization. For example, `MaybeUninit<usize>::zeroed()` is initialized,
but `MaybeUninit<&'static i32>::zeroed()` is not because references must not
be null.

Note that if `T` has padding bytes, those bytes are *not* preserved when the
`MaybeUninit<T>` value is returned from this function, so those bytes are not
guaranteed to be zeroed.

Note that dropping a `MaybeUninit<T>` will never call `T`'s drop code.
It is your responsibility to make sure `T` gets dropped if it got initialized.

## Example

Correct usage of this function: initializing a struct with zero, where all
fields of the struct can hold the bit-pattern 0 as a valid value.

```rust
use std::mem::MaybeUninit;

let x = MaybeUninit::<(u8, bool)>::zeroed();
let x = unsafe { x.assume_init() };
assert_eq!(x, (0, false));
```

This can be used in const contexts, such as to indicate the end of static arrays for
plugin registration.

*Incorrect* usage of this function: calling `x.zeroed().assume_init()`
when `0` is not a valid bit-pattern for the type:

```rust,no_run
use std::mem::MaybeUninit;

enum NotZero { One = 1, Two = 2 }

let x = MaybeUninit::<(u8, NotZero)>::zeroed();
let x = unsafe { x.assume_init() };
// Inside a pair, we create a `NotZero` that does not have a valid discriminant.
// This is undefined behavior. ⚠️
```

Source: [`maybe_uninit.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/maybe_uninit.rs#L480).
