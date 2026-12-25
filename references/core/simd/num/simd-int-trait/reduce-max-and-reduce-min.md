# `SimdInt`: `reduce_max` and `reduce_min`

## `reduce_max`

```rust
fn reduce_max(self) -> Self::Scalar
```

Required. Nightly-only: `portable_simd`.

Returns the maximum element in the vector.

### Examples

```rust
# #![feature(portable_simd)]
# #[cfg(feature = "as_crate")] use core_simd::simd;
# #[cfg(not(feature = "as_crate"))] use core::simd;
# use simd::prelude::*;
let v = i32x4::from_array([1, 2, 3, 4]);
assert_eq!(v.reduce_max(), 4);
```

## `reduce_min`

```rust
fn reduce_min(self) -> Self::Scalar
```

Required. Nightly-only: `portable_simd`.

Returns the minimum element in the vector.

### Examples

```rust
# #![feature(portable_simd)]
# #[cfg(feature = "as_crate")] use core_simd::simd;
# #[cfg(not(feature = "as_crate"))] use core::simd;
# use simd::prelude::*;
let v = i32x4::from_array([1, 2, 3, 4]);
assert_eq!(v.reduce_min(), 1);
```

Source: [`int.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/simd/num/int.rs#L189).
