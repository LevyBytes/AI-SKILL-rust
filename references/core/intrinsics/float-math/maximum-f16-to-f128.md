# Maximum propagating NaN: `maximumf16`, `maximumf32`, `maximumf64` and `maximumf128`

## `maximumf16`

```rust
pub const fn maximumf16(x: f16, y: f16) -> f16
```

`std::intrinsics::maximumf16`, also `core::intrinsics::maximumf16`. Nightly-only: `core_intrinsics`.

Returns the maximum of two `f16` values, propagating NaN.

This behaves like IEEE 754-2019 maximum. In particular:
If one of the arguments is NaN, then a NaN is returned using the usual NaN propagation rules.
For this operation, -0.0 is considered to be strictly less than +0.0.

[Safe to call, unlike most intrinsics](../abort-breakpoint-and-catch-unwind.md#abort).

## `maximumf32`

```rust
pub const fn maximumf32(x: f32, y: f32) -> f32
```

`std::intrinsics::maximumf32`, also `core::intrinsics::maximumf32`. Nightly-only: `core_intrinsics`.

Returns the maximum of two `f32` values, propagating NaN.

This behaves like IEEE 754-2019 maximum. In particular:
If one of the arguments is NaN, then a NaN is returned using the usual NaN propagation rules.
For this operation, -0.0 is considered to be strictly less than +0.0.

[Safe to call, unlike most intrinsics](../abort-breakpoint-and-catch-unwind.md#abort).

## `maximumf64`

```rust
pub const fn maximumf64(x: f64, y: f64) -> f64
```

`std::intrinsics::maximumf64`, also `core::intrinsics::maximumf64`. Nightly-only: `core_intrinsics`.

Returns the maximum of two `f64` values, propagating NaN.

This behaves like IEEE 754-2019 maximum. In particular:
If one of the arguments is NaN, then a NaN is returned using the usual NaN propagation rules.
For this operation, -0.0 is considered to be strictly less than +0.0.

[Safe to call, unlike most intrinsics](../abort-breakpoint-and-catch-unwind.md#abort).

## `maximumf128`

```rust
pub const fn maximumf128(x: f128, y: f128) -> f128
```

`std::intrinsics::maximumf128`, also `core::intrinsics::maximumf128`. Nightly-only: `core_intrinsics`.

Returns the maximum of two `f128` values, propagating NaN.

This behaves like IEEE 754-2019 maximum. In particular:
If one of the arguments is NaN, then a NaN is returned using the usual NaN propagation rules.
For this operation, -0.0 is considered to be strictly less than +0.0.

[Safe to call, unlike most intrinsics](../abort-breakpoint-and-catch-unwind.md#abort).

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L3591).
