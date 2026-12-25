# `SimdFloat` trait with its `Mask` and `Scalar` types

## `std::simd::num::SimdFloat` trait

```rust
pub trait SimdFloat: Copy
```

`std::simd::num::SimdFloat`, also `core::simd::num::SimdFloat`.

Nightly-only: `portable_simd`.

Operations on SIMD vectors of floats.

## `Mask`

```rust
type Mask
```

Required. Nightly-only: `portable_simd`.

Mask type used for manipulating this SIMD vector type.

## `Scalar`

```rust
type Scalar
```

Required. Nightly-only: `portable_simd`.

Scalar type contained by this SIMD vector type.

Source: [`float.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/simd/num/float.rs#L7).
