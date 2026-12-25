# Fused multiply-add intrinsics: `fmaf16`, `fmaf32`, `fmaf64` and `fmaf128`

## `fmaf16`

```rust
pub const fn fmaf16(a: f16, b: f16, c: f16) -> f16
```

`std::intrinsics::fmaf16`, also `core::intrinsics::fmaf16`. Nightly-only: `core_intrinsics`.

Returns `a * b + c` without rounding the intermediate result for `f16` values.

The stabilized version of this intrinsic is
[`f16::mul_add`](../../primitive-types/float-types/mul-add.md)

## `fmaf32`

```rust
pub const fn fmaf32(a: f32, b: f32, c: f32) -> f32
```

`std::intrinsics::fmaf32`, also `core::intrinsics::fmaf32`. Nightly-only: `core_intrinsics`.

Returns `a * b + c` without rounding the intermediate result for `f32` values.

The stabilized version of this intrinsic is
[`f32::mul_add`](../../../std/primitive-types/float-types/mul-add.md)

## `fmaf64`

```rust
pub const fn fmaf64(a: f64, b: f64, c: f64) -> f64
```

`std::intrinsics::fmaf64`, also `core::intrinsics::fmaf64`. Nightly-only: `core_intrinsics`.

Returns `a * b + c` without rounding the intermediate result for `f64` values.

The stabilized version of this intrinsic is
[`f64::mul_add`](../../../std/primitive-types/float-types/mul-add.md)

## `fmaf128`

```rust
pub const fn fmaf128(a: f128, b: f128, c: f128) -> f128
```

`std::intrinsics::fmaf128`, also `core::intrinsics::fmaf128`. Nightly-only: `core_intrinsics`.

Returns `a * b + c` without rounding the intermediate result for `f128` values.

The stabilized version of this intrinsic is
[`f128::mul_add`](../../primitive-types/float-types/mul-add.md)

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L1367).
