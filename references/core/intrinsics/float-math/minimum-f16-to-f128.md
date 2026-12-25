# Minimum propagating NaN: `minimumf16`, `minimumf32`, `minimumf64` and `minimumf128`

## `minimumf16`

```rust
pub const fn minimumf16(x: f16, y: f16) -> f16
```

`std::intrinsics::minimumf16`, also `core::intrinsics::minimumf16`. Nightly-only: `core_intrinsics`.

Returns the minimum of two `f16` values, propagating NaN.

This behaves like IEEE 754-2019 minimum. In particular:
If one of the arguments is NaN, then a NaN is returned using the usual NaN propagation rules.
For this operation, -0.0 is considered to be strictly less than +0.0.

[Safe to call, unlike most intrinsics](../abort-breakpoint-and-catch-unwind.md#abort).

## `minimumf32`

```rust
pub const fn minimumf32(x: f32, y: f32) -> f32
```

`std::intrinsics::minimumf32`, also `core::intrinsics::minimumf32`. Nightly-only: `core_intrinsics`.

Returns the minimum of two `f32` values, propagating NaN.

This behaves like IEEE 754-2019 minimum. In particular:
If one of the arguments is NaN, then a NaN is returned using the usual NaN propagation rules.
For this operation, -0.0 is considered to be strictly less than +0.0.

[Safe to call, unlike most intrinsics](../abort-breakpoint-and-catch-unwind.md#abort).

## `minimumf64`

```rust
pub const fn minimumf64(x: f64, y: f64) -> f64
```

`std::intrinsics::minimumf64`, also `core::intrinsics::minimumf64`. Nightly-only: `core_intrinsics`.

Returns the minimum of two `f64` values, propagating NaN.

This behaves like IEEE 754-2019 minimum. In particular:
If one of the arguments is NaN, then a NaN is returned using the usual NaN propagation rules.
For this operation, -0.0 is considered to be strictly less than +0.0.

[Safe to call, unlike most intrinsics](../abort-breakpoint-and-catch-unwind.md#abort).

## `minimumf128`

```rust
pub const fn minimumf128(x: f128, y: f128) -> f128
```

`std::intrinsics::minimumf128`, also `core::intrinsics::minimumf128`. Nightly-only: `core_intrinsics`.

Returns the minimum of two `f128` values, propagating NaN.

This behaves like IEEE 754-2019 minimum. In particular:
If one of the arguments is NaN, then a NaN is returned using the usual NaN propagation rules.
For this operation, -0.0 is considered to be strictly less than +0.0.

[Safe to call, unlike most intrinsics](../abort-breakpoint-and-catch-unwind.md#abort).

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L3389).
