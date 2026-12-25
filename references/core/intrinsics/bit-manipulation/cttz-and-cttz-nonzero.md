# Counting trailing zeros: `cttz` and `cttz_nonzero`

## `cttz`

```rust
pub const fn cttz<T: Copy>(x: T) -> u32
```

`std::intrinsics::cttz`, also `core::intrinsics::cttz`. Nightly-only: `core_intrinsics`.

Returns the number of trailing unset bits (zeroes) in an integer type `T`.

[Safe to call, unlike most intrinsics](../abort-breakpoint-and-catch-unwind.md#abort).

The stabilized versions of this intrinsic are available on the integer
primitives via the `trailing_zeros` method. For example,
[`u32::trailing_zeros`](../../primitive-types/integer-types/bit-operations/trailing-zeros-and-trailing-ones.md#trailing_zeros)

### Examples

```rust
#![feature(core_intrinsics)]
# #![allow(internal_features)]

use std::intrinsics::cttz;

let x = 0b0011_1000_u8;
let num_trailing = cttz(x);
assert_eq!(num_trailing, 3);
```

An `x` with value `0` will return the bit width of `T`:

```rust
#![feature(core_intrinsics)]
# #![allow(internal_features)]

use std::intrinsics::cttz;

let x = 0u16;
let num_trailing = cttz(x);
assert_eq!(num_trailing, 16);
```

## `cttz_nonzero`

```rust
pub const unsafe fn cttz_nonzero<T: Copy>(x: T) -> u32
```

`std::intrinsics::cttz_nonzero`, also `core::intrinsics::cttz_nonzero`. Nightly-only: `core_intrinsics`.

Like `cttz`, but extra-unsafe as it returns `undef` when
given an `x` with value `0`.

This intrinsic does not have a stable counterpart.

### Examples

```rust
#![feature(core_intrinsics)]
# #![allow(internal_features)]

use std::intrinsics::cttz_nonzero;

let x = 0b0011_1000_u8;
let num_trailing = unsafe { cttz_nonzero(x) };
assert_eq!(num_trailing, 3);
```

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L1883).
