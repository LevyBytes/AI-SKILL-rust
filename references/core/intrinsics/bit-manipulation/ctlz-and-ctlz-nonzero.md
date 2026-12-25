# Counting leading zeros: `ctlz` and `ctlz_nonzero`

## `ctlz`

```rust
pub const fn ctlz<T: Copy>(x: T) -> u32
```

`std::intrinsics::ctlz`, also `core::intrinsics::ctlz`. Nightly-only: `core_intrinsics`.

Returns the number of leading unset bits (zeroes) in an integer type `T`.

[Safe to call, unlike most intrinsics](../abort-breakpoint-and-catch-unwind.md#abort).

The stabilized versions of this intrinsic are available on the integer
primitives via the `leading_zeros` method. For example,
[`u32::leading_zeros`](../../primitive-types/integer-types/bit-operations/leading-zeros-and-leading-ones.md#leading_zeros)

### Examples

```rust
#![feature(core_intrinsics)]
# #![allow(internal_features)]

use std::intrinsics::ctlz;

let x = 0b0001_1100_u8;
let num_leading = ctlz(x);
assert_eq!(num_leading, 3);
```

An `x` with value `0` will return the bit width of `T`.

```rust
#![feature(core_intrinsics)]
# #![allow(internal_features)]

use std::intrinsics::ctlz;

let x = 0u16;
let num_leading = ctlz(x);
assert_eq!(num_leading, 16);
```

## `ctlz_nonzero`

```rust
pub const unsafe fn ctlz_nonzero<T: Copy>(x: T) -> u32
```

`std::intrinsics::ctlz_nonzero`, also `core::intrinsics::ctlz_nonzero`. Nightly-only: `core_intrinsics`.

Like `ctlz`, but extra-unsafe as it returns `undef` when
given an `x` with value `0`.

This intrinsic does not have a stable counterpart.

### Examples

```rust
#![feature(core_intrinsics)]
# #![allow(internal_features)]

use std::intrinsics::ctlz_nonzero;

let x = 0b0001_1100_u8;
let num_leading = unsafe { ctlz_nonzero(x) };
assert_eq!(num_leading, 3);
```

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L1820).
