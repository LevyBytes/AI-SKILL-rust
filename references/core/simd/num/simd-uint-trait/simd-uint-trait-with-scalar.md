# `SimdUint` trait with its `Scalar` type

## `std::simd::num::SimdUint` trait

```rust
pub trait SimdUint: Copy
```

`std::simd::num::SimdUint`, also `core::simd::num::SimdUint`.

Nightly-only: `portable_simd`.

Operations on SIMD vectors of unsigned integers.

## `Scalar`

```rust
type Scalar
```

Required. Nightly-only: `portable_simd`.

Scalar type contained by this SIMD vector type.

Source: [`uint.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/simd/num/uint.rs#L4).
