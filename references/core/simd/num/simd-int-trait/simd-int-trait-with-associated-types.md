# `SimdInt` trait with its `Mask`, `Scalar` and `Unsigned` types

## `std::simd::num::SimdInt` trait

```rust
pub trait SimdInt: Copy
```

`std::simd::num::SimdInt`, also `core::simd::num::SimdInt`.

Nightly-only: `portable_simd`.

Operations on SIMD vectors of signed integers.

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

## `Unsigned`

```rust
type Unsigned
```

Required. Nightly-only: `portable_simd`.

A SIMD vector of unsigned integers with the same element size.

Source: [`int.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/simd/num/int.rs#L6).
