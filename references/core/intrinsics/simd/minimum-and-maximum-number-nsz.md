# SIMD intrinsics: `simd_minimum_number_nsz` and `simd_maximum_number_nsz`

## `simd_minimum_number_nsz`

```rust
pub const unsafe fn simd_minimum_number_nsz<T>(x: T, y: T) -> T
```

`std::intrinsics::simd::simd_minimum_number_nsz`, also `core::intrinsics::simd::simd_minimum_number_nsz`. Nightly-only: `core_intrinsics`.

Returns the minimum of two vectors, elementwise.

`T` must be a vector of floating-point primitive types.

This behaves like IEEE 754-2019 minimumNumber, *except* that it does not order signed
zeros deterministically. In particular, for each vector lane:
If one of the arguments is NaN (quiet or signaling), then the other argument is returned. If
both arguments are NaN, returns NaN. If the inputs compare equal (such as for the case of `+0.0`
and `-0.0`), either input may be returned non-deterministically.

## `simd_maximum_number_nsz`

```rust
pub const unsafe fn simd_maximum_number_nsz<T>(x: T, y: T) -> T
```

`std::intrinsics::simd::simd_maximum_number_nsz`, also `core::intrinsics::simd::simd_maximum_number_nsz`. Nightly-only: `core_intrinsics`.

Returns the maximum of two vectors, elementwise.

`T` must be a vector of floating-point primitive types.

This behaves like IEEE 754-2019 maximumNumber, *except* that it does not order signed
zeros deterministically. In particular, for each vector lane:
If one of the arguments is NaN (quiet or signaling), then the other argument is returned. If
both arguments are NaN, returns NaN. If the inputs compare equal (such as for the case of `+0.0`
and `-0.0`), either input may be returned non-deterministically.

Source: [`simd`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/simd/mod.rs#L264).
