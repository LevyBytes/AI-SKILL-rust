# SIMD intrinsics: `simd_div` and `simd_rem`

## `simd_div`

```rust
pub const unsafe fn simd_div<T>(lhs: T, rhs: T) -> T
```

`std::intrinsics::simd::simd_div`, also `core::intrinsics::simd::simd_div`. Nightly-only: `core_intrinsics`.

Divides `lhs` by `rhs` elementwise.

`T` must be a vector of integers or floats.

### Safety

For integers, `rhs` must not contain any zero elements.
Additionally for signed integers, `<int>::MIN / -1` is undefined behavior.

## `simd_rem`

```rust
pub const unsafe fn simd_rem<T>(lhs: T, rhs: T) -> T
```

`std::intrinsics::simd::simd_rem`, also `core::intrinsics::simd::simd_rem`. Nightly-only: `core_intrinsics`.

Returns remainder of two vectors elementwise.

`T` must be a vector of integers or floats.

### Safety

For integers, `rhs` must not contain any zero elements.
Additionally for signed integers, `<int>::MIN / -1` is undefined behavior.

Source: [`simd`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/simd/mod.rs#L97).
