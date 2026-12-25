# Maybe-fused multiply-add intrinsics: `fmuladdf16`, `fmuladdf32`, `fmuladdf64` and `fmuladdf128`

## `fmuladdf16`

```rust
pub const fn fmuladdf16(a: f16, b: f16, c: f16) -> f16
```

`std::intrinsics::fmuladdf16`, also `core::intrinsics::fmuladdf16`. Nightly-only: `core_intrinsics`.

Returns `a * b + c` for `f16` values, non-deterministically executing
either a fused multiply-add or two operations with rounding of the
intermediate result.

The operation is fused if the code generator determines that target
instruction set has support for a fused operation, and that the fused
operation is more efficient than the equivalent, separate pair of mul
and add instructions. It is unspecified whether or not a fused operation
is selected, and that may depend on optimization level and context, for
example.

## `fmuladdf32`

```rust
pub const fn fmuladdf32(a: f32, b: f32, c: f32) -> f32
```

`std::intrinsics::fmuladdf32`, also `core::intrinsics::fmuladdf32`. Nightly-only: `core_intrinsics`.

Returns `a * b + c` for `f32` values, non-deterministically executing
either a fused multiply-add or two operations with rounding of the
intermediate result.

The operation is fused if the code generator determines that target
instruction set has support for a fused operation, and that the fused
operation is more efficient than the equivalent, separate pair of mul
and add instructions. It is unspecified whether or not a fused operation
is selected, and that may depend on optimization level and context, for
example.

## `fmuladdf64`

```rust
pub const fn fmuladdf64(a: f64, b: f64, c: f64) -> f64
```

`std::intrinsics::fmuladdf64`, also `core::intrinsics::fmuladdf64`. Nightly-only: `core_intrinsics`.

Returns `a * b + c` for `f64` values, non-deterministically executing
either a fused multiply-add or two operations with rounding of the
intermediate result.

The operation is fused if the code generator determines that target
instruction set has support for a fused operation, and that the fused
operation is more efficient than the equivalent, separate pair of mul
and add instructions. It is unspecified whether or not a fused operation
is selected, and that may depend on optimization level and context, for
example.

## `fmuladdf128`

```rust
pub const fn fmuladdf128(a: f128, b: f128, c: f128) -> f128
```

`std::intrinsics::fmuladdf128`, also `core::intrinsics::fmuladdf128`. Nightly-only: `core_intrinsics`.

Returns `a * b + c` for `f128` values, non-deterministically executing
either a fused multiply-add or two operations with rounding of the
intermediate result.

The operation is fused if the code generator determines that target
instruction set has support for a fused operation, and that the fused
operation is more efficient than the equivalent, separate pair of mul
and add instructions. It is unspecified whether or not a fused operation
is selected, and that may depend on optimization level and context, for
example.

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L1410).
