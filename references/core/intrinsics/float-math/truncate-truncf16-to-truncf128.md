# Rounding toward zero: `truncf16`, `truncf32`, `truncf64` and `truncf128`

## `truncf16`

```rust
pub const fn truncf16(x: f16) -> f16
```

`std::intrinsics::truncf16`, also `core::intrinsics::truncf16`. Nightly-only: `core_intrinsics`.

Returns the integer part of an `f16`.

The stabilized version of this intrinsic is
[`f16::trunc`](../../primitive-types/float-types/trunc.md#trunc)

## `truncf32`

```rust
pub const fn truncf32(x: f32) -> f32
```

`std::intrinsics::truncf32`, also `core::intrinsics::truncf32`. Nightly-only: `core_intrinsics`.

Returns the integer part of an `f32`.

The stabilized version of this intrinsic is
[`f32::trunc`](../../../std/primitive-types/float-types/trunc-and-fract.md#trunc)

## `truncf64`

```rust
pub const fn truncf64(x: f64) -> f64
```

`std::intrinsics::truncf64`, also `core::intrinsics::truncf64`. Nightly-only: `core_intrinsics`.

Returns the integer part of an `f64`.

The stabilized version of this intrinsic is
[`f64::trunc`](../../../std/primitive-types/float-types/trunc-and-fract.md#trunc)

## `truncf128`

```rust
pub const fn truncf128(x: f128) -> f128
```

`std::intrinsics::truncf128`, also `core::intrinsics::truncf128`. Nightly-only: `core_intrinsics`.

Returns the integer part of an `f128`.

The stabilized version of this intrinsic is
[`f128::trunc`](../../primitive-types/float-types/trunc.md#trunc)

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L1542).
