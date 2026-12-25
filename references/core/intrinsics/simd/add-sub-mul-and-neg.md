# SIMD intrinsics: `simd_add`, `simd_sub`, `simd_mul` and `simd_neg`

## `simd_add`

```rust
pub const unsafe fn simd_add<T>(x: T, y: T) -> T
```

`std::intrinsics::simd::simd_add`, also `core::intrinsics::simd::simd_add`. Nightly-only: `core_intrinsics`.

Adds two simd vectors elementwise.

`T` must be a vector of integers or floats.
For integers, wrapping arithmetic is used.

## `simd_sub`

```rust
pub const unsafe fn simd_sub<T>(lhs: T, rhs: T) -> T
```

`std::intrinsics::simd::simd_sub`, also `core::intrinsics::simd::simd_sub`. Nightly-only: `core_intrinsics`.

Subtracts `rhs` from `lhs` elementwise.

`T` must be a vector of integers or floats.
For integers, wrapping arithmetic is used.

## `simd_mul`

```rust
pub const unsafe fn simd_mul<T>(x: T, y: T) -> T
```

`std::intrinsics::simd::simd_mul`, also `core::intrinsics::simd::simd_mul`. Nightly-only: `core_intrinsics`.

Multiplies two simd vectors elementwise.

`T` must be a vector of integers or floats.
For integers, wrapping arithmetic is used.

## `simd_neg`

```rust
pub const unsafe fn simd_neg<T>(x: T) -> T
```

`std::intrinsics::simd::simd_neg`, also `core::intrinsics::simd::simd_neg`. Nightly-only: `core_intrinsics`.

Negates a vector elementwise.

`T` must be a vector of integers or floats.
For integers, wrapping arithmetic is used.

Source: [`simd`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/simd/mod.rs#L70).
