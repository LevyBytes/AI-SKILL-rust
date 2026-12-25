# Rounding up: `ceilf16`, `ceilf32`, `ceilf64` and `ceilf128`

## `ceilf16`

```rust
pub const fn ceilf16(x: f16) -> f16
```

`std::intrinsics::ceilf16`, also `core::intrinsics::ceilf16`. Nightly-only: `core_intrinsics`.

Returns the smallest integer greater than or equal to an `f16`.

The stabilized version of this intrinsic is
[`f16::ceil`](../../primitive-types/float-types/floor-and-ceil.md#ceil)

## `ceilf32`

```rust
pub const fn ceilf32(x: f32) -> f32
```

`std::intrinsics::ceilf32`, also `core::intrinsics::ceilf32`. Nightly-only: `core_intrinsics`.

Returns the smallest integer greater than or equal to an `f32`.

The stabilized version of this intrinsic is
[`f32::ceil`](../../../std/primitive-types/float-types/floor-and-ceil.md#ceil)

## `ceilf64`

```rust
pub const fn ceilf64(x: f64) -> f64
```

`std::intrinsics::ceilf64`, also `core::intrinsics::ceilf64`. Nightly-only: `core_intrinsics`.

Returns the smallest integer greater than or equal to an `f64`.

The stabilized version of this intrinsic is
[`f64::ceil`](../../../std/primitive-types/float-types/floor-and-ceil.md#ceil)

## `ceilf128`

```rust
pub const fn ceilf128(x: f128) -> f128
```

`std::intrinsics::ceilf128`, also `core::intrinsics::ceilf128`. Nightly-only: `core_intrinsics`.

Returns the smallest integer greater than or equal to an `f128`.

The stabilized version of this intrinsic is
[`f128::ceil`](../../primitive-types/float-types/floor-and-ceil.md#ceil)

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L1506).
