# Copying a sign: `copysignf16`, `copysignf32`, `copysignf64` and `copysignf128`

## `copysignf16`

```rust
pub const fn copysignf16(x: f16, y: f16) -> f16
```

`std::intrinsics::copysignf16`, also `core::intrinsics::copysignf16`. Nightly-only: `core_intrinsics`.

Copies the sign from `y` to `x` for `f16` values.

The stabilized version of this intrinsic is
[`f16::copysign`](../../primitive-types/float-types/copysign.md)

## `copysignf32`

```rust
pub const fn copysignf32(x: f32, y: f32) -> f32
```

`std::intrinsics::copysignf32`, also `core::intrinsics::copysignf32`. Nightly-only: `core_intrinsics`.

Copies the sign from `y` to `x` for `f32` values.

The stabilized version of this intrinsic is
[`f32::copysign`](../../primitive-types/float-types/copysign.md)

## `copysignf64`

```rust
pub const fn copysignf64(x: f64, y: f64) -> f64
```

`std::intrinsics::copysignf64`, also `core::intrinsics::copysignf64`. Nightly-only: `core_intrinsics`.

Copies the sign from `y` to `x` for `f64` values.

The stabilized version of this intrinsic is
[`f64::copysign`](../../primitive-types/float-types/copysign.md)

## `copysignf128`

```rust
pub const fn copysignf128(x: f128, y: f128) -> f128
```

`std::intrinsics::copysignf128`, also `core::intrinsics::copysignf128`. Nightly-only: `core_intrinsics`.

Copies the sign from `y` to `x` for `f128` values.

The stabilized version of this intrinsic is
[`f128::copysign`](../../primitive-types/float-types/copysign.md)

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L3696).
