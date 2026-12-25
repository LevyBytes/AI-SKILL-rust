# `SimdFloat`: converting with `cast` and `to_int_unchecked`

## `cast`

```rust
#[must_use]
fn cast<T: SimdCast>(self) -> Self::Cast<T>
```

Required. Nightly-only: `portable_simd`.

Performs elementwise conversion of this vector's elements to another SIMD-valid type.

This follows the semantics of Rust's `as` conversion for floats (truncating or saturating
at the limits) for each element.

### Example

```rust
# #![feature(portable_simd)]
# #[cfg(feature = "as_crate")] use core_simd::simd;
# #[cfg(not(feature = "as_crate"))] use core::simd;
# use simd::prelude::*;
let floats: Simd<f32, 4> = Simd::from_array([1.9, -4.5, f32::INFINITY, f32::NAN]);
let ints = floats.cast::<i32>();
assert_eq!(ints, Simd::from_array([1, -4, i32::MAX, 0]));

// Formally equivalent, but `Simd::cast` can optimize better.
assert_eq!(ints, Simd::from_array(floats.to_array().map(|x| x as i32)));

// The float conversion does not round-trip.
let floats_again = ints.cast();
assert_ne!(floats, floats_again);
assert_eq!(floats_again, Simd::from_array([1.0, -4.0, 2147483647.0, 0.0]));
```

## `Cast`

```rust
type Cast<T: SimdElement>
```

Required. Nightly-only: `portable_simd`.

A SIMD vector with a different element type.

## `to_int_unchecked`

```rust
unsafe fn to_int_unchecked<I: SimdCast>(self) -> Self::Cast<I>
where
    Self::Scalar: FloatToInt<I>,
```

Required. Nightly-only: `portable_simd`.

Rounds toward zero and converts to the same-width integer type, assuming that
the value is finite and fits in that type.

### Safety

The value must:

* Not be NaN
* Not be infinite
* Be representable in the return type, after truncating off its fractional part

If these requirements are infeasible or costly, consider using the safe function [cast](cast-and-to-int-unchecked.md),
which saturates on conversion.

Source: [`float.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/simd/num/float.rs#L44).
