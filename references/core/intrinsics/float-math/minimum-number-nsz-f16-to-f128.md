# Minimum ignoring NaN: `minimum_number_nsz_f16`, `minimum_number_nsz_f32`, `minimum_number_nsz_f64` and `minimum_number_nsz_f128`

## `minimum_number_nsz_f16`

```rust
pub const fn minimum_number_nsz_f16(x: f16, y: f16) -> f16
```

`std::intrinsics::minimum_number_nsz_f16`, also `core::intrinsics::minimum_number_nsz_f16`. Nightly-only: `core_intrinsics`.

Returns the minimum of two `f16` values, ignoring NaN.

This behaves like IEEE 754-2019 minimumNumber, *except* that it does not order signed
zeros deterministically. In particular:
If one of the arguments is NaN (quiet or signaling), then the other argument is returned. If
both arguments are NaN, returns NaN. If the inputs compare equal (such as for the case of `+0.0`
and `-0.0`), either input may be returned non-deterministically.

[Safe to call, unlike most intrinsics](../abort-breakpoint-and-catch-unwind.md#abort).

The stabilized version of this intrinsic is [`f16::min`](../../primitive-types/float-types/comparison-and-clamping/max-and-min.md#min).

## `minimum_number_nsz_f32`

```rust
pub const fn minimum_number_nsz_f32(x: f32, y: f32) -> f32
```

`std::intrinsics::minimum_number_nsz_f32`, also `core::intrinsics::minimum_number_nsz_f32`. Nightly-only: `core_intrinsics`.

Returns the minimum of two `f32` values, ignoring NaN.

This behaves like IEEE 754-2019 minimumNumber, *except* that it does not order signed
zeros deterministically. In particular:
If one of the arguments is NaN (quiet or signaling), then the other argument is returned. If
both arguments are NaN, returns NaN. If the inputs compare equal (such as for the case of `+0.0`
and `-0.0`), either input may be returned non-deterministically.

[Safe to call, unlike most intrinsics](../abort-breakpoint-and-catch-unwind.md#abort).

The stabilized version of this intrinsic is [`f32::min`](../../primitive-types/float-types/comparison-and-clamping/max-and-min.md#min).

## `minimum_number_nsz_f64`

```rust
pub const fn minimum_number_nsz_f64(x: f64, y: f64) -> f64
```

`std::intrinsics::minimum_number_nsz_f64`, also `core::intrinsics::minimum_number_nsz_f64`. Nightly-only: `core_intrinsics`.

Returns the minimum of two `f64` values, ignoring NaN.

This behaves like IEEE 754-2019 minimumNumber, *except* that it does not order signed
zeros deterministically. In particular:
If one of the arguments is NaN (quiet or signaling), then the other argument is returned. If
both arguments are NaN, returns NaN. If the inputs compare equal (such as for the case of `+0.0`
and `-0.0`), either input may be returned non-deterministically.

[Safe to call, unlike most intrinsics](../abort-breakpoint-and-catch-unwind.md#abort).

The stabilized version of this intrinsic is [`f64::min`](../../primitive-types/float-types/comparison-and-clamping/max-and-min.md#min).

## `minimum_number_nsz_f128`

```rust
pub const fn minimum_number_nsz_f128(x: f128, y: f128) -> f128
```

`std::intrinsics::minimum_number_nsz_f128`, also `core::intrinsics::minimum_number_nsz_f128`. Nightly-only: `core_intrinsics`.

Returns the minimum of two `f128` values, ignoring NaN.

This behaves like IEEE 754-2019 minimumNumber, *except* that it does not order signed
zeros deterministically. In particular:
If one of the arguments is NaN (quiet or signaling), then the other argument is returned. If
both arguments are NaN, returns NaN. If the inputs compare equal (such as for the case of `+0.0`
and `-0.0`), either input may be returned non-deterministically.

[Safe to call, unlike most intrinsics](../abort-breakpoint-and-catch-unwind.md#abort).

The stabilized version of this intrinsic is [`f128::min`](../../primitive-types/float-types/comparison-and-clamping/max-and-min.md#min).

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L3291).
