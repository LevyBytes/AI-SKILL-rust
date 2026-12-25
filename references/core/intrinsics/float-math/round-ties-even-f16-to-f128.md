# Rounding halves to even: `round_ties_even_f16`, `round_ties_even_f32`, `round_ties_even_f64` and `round_ties_even_f128`

## `round_ties_even_f16`

```rust
pub const fn round_ties_even_f16(x: f16) -> f16
```

`std::intrinsics::round_ties_even_f16`, also `core::intrinsics::round_ties_even_f16`. Nightly-only: `core_intrinsics`.

Returns the nearest integer to an `f16`. Rounds half-way cases to the number with an even
least significant digit.

The stabilized version of this intrinsic is
[`f16::round_ties_even`](../../primitive-types/float-types/round-ties-even.md#round_ties_even)

## `round_ties_even_f32`

```rust
pub const fn round_ties_even_f32(x: f32) -> f32
```

`std::intrinsics::round_ties_even_f32`, also `core::intrinsics::round_ties_even_f32`. Nightly-only: `core_intrinsics`.

Returns the nearest integer to an `f32`. Rounds half-way cases to the number with an even
least significant digit.

The stabilized version of this intrinsic is
[`f32::round_ties_even`](../../../std/primitive-types/float-types/round-and-round-ties-even.md#round_ties_even)

## `round_ties_even_f64`

```rust
pub const fn round_ties_even_f64(x: f64) -> f64
```

`std::intrinsics::round_ties_even_f64`, also `core::intrinsics::round_ties_even_f64`. Nightly-only: `core_intrinsics`.

Returns the nearest integer to an `f64`. Rounds half-way cases to the number with an even
least significant digit.

The stabilized version of this intrinsic is
[`f64::round_ties_even`](../../../std/primitive-types/float-types/round-and-round-ties-even.md#round_ties_even)

## `round_ties_even_f128`

```rust
pub const fn round_ties_even_f128(x: f128) -> f128
```

`std::intrinsics::round_ties_even_f128`, also `core::intrinsics::round_ties_even_f128`. Nightly-only: `core_intrinsics`.

Returns the nearest integer to an `f128`. Rounds half-way cases to the number with an even
least significant digit.

The stabilized version of this intrinsic is
[`f128::round_ties_even`](../../primitive-types/float-types/round-ties-even.md#round_ties_even)

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L1579).
