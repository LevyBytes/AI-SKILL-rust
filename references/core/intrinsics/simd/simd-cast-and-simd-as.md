# SIMD intrinsics: `simd_cast` and `simd_as`

## `simd_cast`

```rust
pub const unsafe fn simd_cast<T, U>(x: T) -> U
```

`std::intrinsics::simd::simd_cast`, also `core::intrinsics::simd::simd_cast`. Nightly-only: `core_intrinsics`.

Numerically casts a vector, elementwise.

`T` and `U` must be vectors of integers or floats, and must have the same length.

When casting floats to integers, the result is truncated. Out-of-bounds result lead to UB.
When casting integers to floats, the result is rounded.
Otherwise, truncates or extends the value, maintaining the sign for signed integers.

### Safety

Casting from integer types is always safe.
Casting between two float types is also always safe.

Casting floats to integers truncates, following the same rules as `to_int_unchecked`.
Specifically, each element must:

* Not be `NaN`
* Not be infinite
* Be representable in the return type, after truncating off its fractional part

## `simd_as`

```rust
pub const unsafe fn simd_as<T, U>(x: T) -> U
```

`std::intrinsics::simd::simd_as`, also `core::intrinsics::simd::simd_as`. Nightly-only: `core_intrinsics`.

Numerically casts a vector, elementwise.

`T` and `U` be a vectors of integers or floats, and must have the same length.

Like `simd_cast`, but saturates float-to-integer conversions (NaN becomes 0).
This matches regular `as` and is always safe.

When casting floats to integers, the result is truncated.
When casting integers to floats, the result is rounded.
Otherwise, truncates or extends the value, maintaining the sign for signed integers.

Source: [`simd`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/simd/mod.rs#L222).
