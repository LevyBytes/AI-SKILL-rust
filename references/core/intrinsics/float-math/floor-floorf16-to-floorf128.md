# Rounding down: `floorf16`, `floorf32`, `floorf64` and `floorf128`

## `floorf16`

```rust
pub const fn floorf16(x: f16) -> f16
```

`std::intrinsics::floorf16`, also `core::intrinsics::floorf16`. Nightly-only: `core_intrinsics`.

Returns the largest integer less than or equal to an `f16`.

The stabilized version of this intrinsic is
[`f16::floor`](../../primitive-types/float-types/floor-and-ceil.md#floor)

## `floorf32`

```rust
pub const fn floorf32(x: f32) -> f32
```

`std::intrinsics::floorf32`, also `core::intrinsics::floorf32`. Nightly-only: `core_intrinsics`.

Returns the largest integer less than or equal to an `f32`.

The stabilized version of this intrinsic is
[`f32::floor`](../../../std/primitive-types/float-types/floor-and-ceil.md#floor)

## `floorf64`

```rust
pub const fn floorf64(x: f64) -> f64
```

`std::intrinsics::floorf64`, also `core::intrinsics::floorf64`. Nightly-only: `core_intrinsics`.

Returns the largest integer less than or equal to an `f64`.

The stabilized version of this intrinsic is
[`f64::floor`](../../../std/primitive-types/float-types/floor-and-ceil.md#floor)

## `floorf128`

```rust
pub const fn floorf128(x: f128) -> f128
```

`std::intrinsics::floorf128`, also `core::intrinsics::floorf128`. Nightly-only: `core_intrinsics`.

Returns the largest integer less than or equal to an `f128`.

The stabilized version of this intrinsic is
[`f128::floor`](../../primitive-types/float-types/floor-and-ceil.md#floor)

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L1470).
