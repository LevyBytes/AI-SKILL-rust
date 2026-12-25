# SIMD intrinsics: `simd_shl` and `simd_shr`

## `simd_shl`

```rust
pub const unsafe fn simd_shl<T>(lhs: T, rhs: T) -> T
```

`std::intrinsics::simd::simd_shl`, also `core::intrinsics::simd::simd_shl`. Nightly-only: `core_intrinsics`.

Shifts vector left elementwise, with UB on overflow.

Shifts `lhs` left by `rhs`, shifting in zeros.

`T` must be a vector of integers.

### Safety

Each element of `rhs` must be in `0..<int>::BITS`.

## `simd_shr`

```rust
pub const unsafe fn simd_shr<T>(lhs: T, rhs: T) -> T
```

`std::intrinsics::simd::simd_shr`, also `core::intrinsics::simd::simd_shr`. Nightly-only: `core_intrinsics`.

Shifts vector right elementwise, with UB on overflow.

`T` must be a vector of integers.

Shifts `lhs` right by `rhs`, shifting in sign bits for signed types.

### Safety

Each element of `rhs` must be in `0..<int>::BITS`.

Source: [`simd`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/simd/mod.rs#L121).
