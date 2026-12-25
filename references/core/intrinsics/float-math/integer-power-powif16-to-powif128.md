# Integer power intrinsics: `powif16`, `powif32`, `powif64` and `powif128`

## `powif16`

```rust
pub fn powif16(a: f16, x: i32) -> f16
```

`std::intrinsics::powif16`, also `core::intrinsics::powif16`. Nightly-only: `core_intrinsics`.

Raises an `f16` to an integer power.

The stabilized version of this intrinsic is
[`f16::powi`](../../primitive-types/float-types/powi.md)

## `powif32`

```rust
pub fn powif32(a: f32, x: i32) -> f32
```

`std::intrinsics::powif32`, also `core::intrinsics::powif32`. Nightly-only: `core_intrinsics`.

Raises an `f32` to an integer power.

The stabilized version of this intrinsic is
[`f32::powi`](../../../std/primitive-types/float-types/powi.md#powi)

## `powif64`

```rust
pub fn powif64(a: f64, x: i32) -> f64
```

`std::intrinsics::powif64`, also `core::intrinsics::powif64`. Nightly-only: `core_intrinsics`.

Raises an `f64` to an integer power.

The stabilized version of this intrinsic is
[`f64::powi`](../../../std/primitive-types/float-types/powi.md#powi)

## `powif128`

```rust
pub fn powif128(a: f128, x: i32) -> f128
```

`std::intrinsics::powif128`, also `core::intrinsics::powif128`. Nightly-only: `core_intrinsics`.

Raises an `f128` to an integer power.

The stabilized version of this intrinsic is
[`f128::powi`](../../primitive-types/float-types/powi.md)

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L1143).
