# `SimdFloat`: `reduce_sum` and `reduce_product`

## `reduce_sum`

```rust
fn reduce_sum(self) -> Self::Scalar
```

Required. Nightly-only: `portable_simd`.

Returns the sum of the elements of the vector.

### Examples

```rust
# #![feature(portable_simd)]
# #[cfg(feature = "as_crate")] use core_simd::simd;
# #[cfg(not(feature = "as_crate"))] use core::simd;
# use simd::prelude::*;
let v = f32x2::from_array([1., 2.]);
assert_eq!(v.reduce_sum(), 3.);
```

## `reduce_product`

```rust
fn reduce_product(self) -> Self::Scalar
```

Required. Nightly-only: `portable_simd`.

Reducing multiply.  Returns the product of the elements of the vector.

### Examples

```rust
# #![feature(portable_simd)]
# #[cfg(feature = "as_crate")] use core_simd::simd;
# #[cfg(not(feature = "as_crate"))] use core::simd;
# use simd::prelude::*;
let v = f32x2::from_array([3., 4.]);
assert_eq!(v.reduce_product(), 12.);
```

Source: [`float.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/simd/num/float.rs#L168).
