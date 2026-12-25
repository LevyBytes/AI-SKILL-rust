# `MaybeUninit`: why uninitialized and zeroed values are undefined behavior

## Initialization invariant

The compiler, in general, assumes that a variable is [properly initialized or "valid"](../../../language/unsafety/invalid-values-by-type.md)
according to the requirements of the variable's type. For example, a variable of
reference type must be aligned and non-null. This is an invariant that must
*always* be upheld, even in unsafe code. As a consequence, zero-initializing a
variable of reference type causes instantaneous undefined behavior,
no matter whether that reference ever gets used to access memory:

```rust,no_run
# #![allow(invalid_value)]
use std::mem::{self, MaybeUninit};

let x: &i32 = unsafe { mem::zeroed() }; // undefined behavior! ⚠️
// The equivalent code with `MaybeUninit<&i32>`:
let x: &i32 = unsafe { MaybeUninit::zeroed().assume_init() }; // undefined behavior! ⚠️
```

This is exploited by the compiler for various optimizations, such as eliding
run-time checks and optimizing `enum` layout.

Similarly, entirely uninitialized memory may have any content, while a `bool` must
always be `true` or `false`. Hence, creating an uninitialized `bool` is undefined behavior:

```rust,no_run
# #![allow(invalid_value)]
use std::mem::{self, MaybeUninit};

let b: bool = unsafe { mem::uninitialized() }; // undefined behavior! ⚠️
// The equivalent code with `MaybeUninit<bool>`:
let b: bool = unsafe { MaybeUninit::uninit().assume_init() }; // undefined behavior! ⚠️
```

Moreover, uninitialized memory is special in that it does not have a fixed value ("fixed"
meaning "it won't change without being written to"). Reading the same uninitialized byte
multiple times can give different results. This makes it undefined behavior to have
uninitialized data in a variable even if that variable has an integer type, which otherwise can
hold any *fixed* bit pattern:

```rust,no_run
# #![allow(invalid_value)]
use std::mem::{self, MaybeUninit};

let x: i32 = unsafe { mem::uninitialized() }; // undefined behavior! ⚠️
// The equivalent code with `MaybeUninit<i32>`:
let x: i32 = unsafe { MaybeUninit::uninit().assume_init() }; // undefined behavior! ⚠️
```

Conversely, sometimes it is okay to not initialize *all* bytes of a `MaybeUninit`
before calling `assume_init`. For instance, padding bytes do not have to be initialized.
See the field-by-field struct initialization example below for a case of that.

[Types with more invariants than being initialized, such as `Vec<T>`](../transmute-copy-function.md#safety).

Source: [`maybe_uninit.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/maybe_uninit.rs#L355).
