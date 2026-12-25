# SIMD comparisons: `simd_eq`, `simd_ne`, `simd_lt`, `simd_le`, `simd_gt` and `simd_ge`

## `simd_eq`

```rust
pub const unsafe fn simd_eq<T, U>(x: T, y: T) -> U
```

`std::intrinsics::simd::simd_eq`, also `core::intrinsics::simd::simd_eq`. Nightly-only: `core_intrinsics`.

Tests elementwise equality of two vectors.

`T` must be a vector of integers or floats.

`U` must be a vector of integers with the same number of elements and element size as `T`.

Returns `0` for false and `!0` for true.

## `simd_ne`

```rust
pub const unsafe fn simd_ne<T, U>(x: T, y: T) -> U
```

`std::intrinsics::simd::simd_ne`, also `core::intrinsics::simd::simd_ne`. Nightly-only: `core_intrinsics`.

Tests elementwise inequality equality of two vectors.

`T` must be a vector of integers or floats.

`U` must be a vector of integers with the same number of elements and element size as `T`.

Returns `0` for false and `!0` for true.

## `simd_lt`

```rust
pub const unsafe fn simd_lt<T, U>(x: T, y: T) -> U
```

`std::intrinsics::simd::simd_lt`, also `core::intrinsics::simd::simd_lt`. Nightly-only: `core_intrinsics`.

Tests if `x` is less than `y`, elementwise.

`T` must be a vector of integers or floats.

`U` must be a vector of integers with the same number of elements and element size as `T`.

Returns `0` for false and `!0` for true.

## `simd_le`

```rust
pub const unsafe fn simd_le<T, U>(x: T, y: T) -> U
```

`std::intrinsics::simd::simd_le`, also `core::intrinsics::simd::simd_le`. Nightly-only: `core_intrinsics`.

Tests if `x` is less than or equal to `y`, elementwise.

`T` must be a vector of integers or floats.

`U` must be a vector of integers with the same number of elements and element size as `T`.

Returns `0` for false and `!0` for true.

## `simd_gt`

```rust
pub const unsafe fn simd_gt<T, U>(x: T, y: T) -> U
```

`std::intrinsics::simd::simd_gt`, also `core::intrinsics::simd::simd_gt`. Nightly-only: `core_intrinsics`.

Tests if `x` is greater than `y`, elementwise.

`T` must be a vector of integers or floats.

`U` must be a vector of integers with the same number of elements and element size as `T`.

Returns `0` for false and `!0` for true.

## `simd_ge`

```rust
pub const unsafe fn simd_ge<T, U>(x: T, y: T) -> U
```

`std::intrinsics::simd::simd_ge`, also `core::intrinsics::simd::simd_ge`. Nightly-only: `core_intrinsics`.

Tests if `x` is greater than or equal to `y`, elementwise.

`T` must be a vector of integers or floats.

`U` must be a vector of integers with the same number of elements and element size as `T`.

Returns `0` for false and `!0` for true.

Source: [`simd`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/simd/mod.rs#L288).
