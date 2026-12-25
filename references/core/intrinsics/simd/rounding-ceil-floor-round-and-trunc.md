# SIMD rounding: `simd_ceil`, `simd_floor`, `simd_round`, `simd_round_ties_even` and `simd_trunc`

## `simd_ceil`

```rust
pub const unsafe fn simd_ceil<T>(x: T) -> T
```

`std::intrinsics::simd::simd_ceil`, also `core::intrinsics::simd::simd_ceil`. Nightly-only: `core_intrinsics`.

Rounds up each element to the next highest integer-valued float.

`T` must be a vector of floats.

## `simd_floor`

```rust
pub const unsafe fn simd_floor<T>(x: T) -> T
```

`std::intrinsics::simd::simd_floor`, also `core::intrinsics::simd::simd_floor`. Nightly-only: `core_intrinsics`.

Rounds down each element to the next lowest integer-valued float.

`T` must be a vector of floats.

## `simd_round`

```rust
pub const unsafe fn simd_round<T>(x: T) -> T
```

`std::intrinsics::simd::simd_round`, also `core::intrinsics::simd::simd_round`. Nightly-only: `core_intrinsics`.

Rounds each element to the closest integer-valued float.
Ties are resolved by rounding away from 0.

`T` must be a vector of floats.

## `simd_round_ties_even`

```rust
pub const unsafe fn simd_round_ties_even<T>(x: T) -> T
```

`std::intrinsics::simd::simd_round_ties_even`, also `core::intrinsics::simd::simd_round_ties_even`. Nightly-only: `core_intrinsics`.

Rounds each element to the closest integer-valued float.
Ties are resolved by rounding to the number with an even least significant digit

`T` must be a vector of floats.

## `simd_trunc`

```rust
pub const unsafe fn simd_trunc<T>(x: T) -> T
```

`std::intrinsics::simd::simd_trunc`, also `core::intrinsics::simd::simd_trunc`. Nightly-only: `core_intrinsics`.

Returns the integer part of each element as an integer-valued float.
In other words, non-integer values are truncated towards zero.

`T` must be a vector of floats.

Source: [`simd`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/simd/mod.rs#L738).
