# Rounding halves away from zero: `roundf16`, `roundf32`, `roundf64` and `roundf128`

## `roundf16`

```rust
pub const fn roundf16(x: f16) -> f16
```

`std::intrinsics::roundf16`, also `core::intrinsics::roundf16`. Nightly-only: `core_intrinsics`.

Returns the nearest integer to an `f16`. Rounds half-way cases away from zero.

The stabilized version of this intrinsic is
[`f16::round`](../../primitive-types/float-types/round.md#round)

## `roundf32`

```rust
pub const fn roundf32(x: f32) -> f32
```

`std::intrinsics::roundf32`, also `core::intrinsics::roundf32`. Nightly-only: `core_intrinsics`.

Returns the nearest integer to an `f32`. Rounds half-way cases away from zero.

The stabilized version of this intrinsic is
[`f32::round`](../../../std/primitive-types/float-types/round-and-round-ties-even.md#round)

## `roundf64`

```rust
pub const fn roundf64(x: f64) -> f64
```

`std::intrinsics::roundf64`, also `core::intrinsics::roundf64`. Nightly-only: `core_intrinsics`.

Returns the nearest integer to an `f64`. Rounds half-way cases away from zero.

The stabilized version of this intrinsic is
[`f64::round`](../../../std/primitive-types/float-types/round-and-round-ties-even.md#round)

## `roundf128`

```rust
pub const fn roundf128(x: f128) -> f128
```

`std::intrinsics::roundf128`, also `core::intrinsics::roundf128`. Nightly-only: `core_intrinsics`.

Returns the nearest integer to an `f128`. Rounds half-way cases away from zero.

The stabilized version of this intrinsic is
[`f128::round`](../../primitive-types/float-types/round.md#round)

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L1621).
