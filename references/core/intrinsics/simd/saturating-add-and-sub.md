# SIMD intrinsics: `simd_saturating_add` and `simd_saturating_sub`

## `simd_saturating_add`

```rust
pub const unsafe fn simd_saturating_add<T>(x: T, y: T) -> T
```

`std::intrinsics::simd::simd_saturating_add`, also `core::intrinsics::simd::simd_saturating_add`. Nightly-only: `core_intrinsics`.

Adds two simd vectors elementwise, with saturation.

`T` must be a vector of integer primitive types.

## `simd_saturating_sub`

```rust
pub const unsafe fn simd_saturating_sub<T>(lhs: T, rhs: T) -> T
```

`std::intrinsics::simd::simd_saturating_sub`, also `core::intrinsics::simd::simd_saturating_sub`. Nightly-only: `core_intrinsics`.

Subtracts two simd vectors elementwise, with saturation.

`T` must be a vector of integer primitive types.

Subtract `rhs` from `lhs`.

Source: [`simd`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/simd/mod.rs#L474).
