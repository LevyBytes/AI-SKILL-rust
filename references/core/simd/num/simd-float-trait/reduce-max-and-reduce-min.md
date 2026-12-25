# `SimdFloat`: `reduce_max` and `reduce_min`

## `reduce_max`

```rust
fn reduce_max(self) -> Self::Scalar
```

Required. Nightly-only: `portable_simd`.

Returns the maximum element in the vector.

Returns values based on equality, so a vector containing both `0.` and `-0.` may
return either.

This function will not return `NaN` unless all elements are `NaN`.

### Examples

```rust
# #![feature(portable_simd)]
# #[cfg(feature = "as_crate")] use core_simd::simd;
# #[cfg(not(feature = "as_crate"))] use core::simd;
# use simd::prelude::*;
let v = f32x2::from_array([1., 2.]);
assert_eq!(v.reduce_max(), 2.);

// NaN values are skipped...
let v = f32x2::from_array([1., f32::NAN]);
assert_eq!(v.reduce_max(), 1.);

// ...unless all values are NaN
let v = f32x2::from_array([f32::NAN, f32::NAN]);
assert!(v.reduce_max().is_nan());
```

## `reduce_min`

```rust
fn reduce_min(self) -> Self::Scalar
```

Required. Nightly-only: `portable_simd`.

Returns the minimum element in the vector.

Returns values based on equality, so a vector containing both `0.` and `-0.` may
return either.

This function will not return `NaN` unless all elements are `NaN`.

### Examples

```rust
# #![feature(portable_simd)]
# #[cfg(feature = "as_crate")] use core_simd::simd;
# #[cfg(not(feature = "as_crate"))] use core::simd;
# use simd::prelude::*;
let v = f32x2::from_array([3., 7.]);
assert_eq!(v.reduce_min(), 3.);

// NaN values are skipped...
let v = f32x2::from_array([1., f32::NAN]);
assert_eq!(v.reduce_min(), 1.);

// ...unless all values are NaN
let v = f32x2::from_array([f32::NAN, f32::NAN]);
assert!(v.reduce_min().is_nan());
```

Source: [`float.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/simd/num/float.rs#L209).
