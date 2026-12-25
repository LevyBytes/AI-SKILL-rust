# SIMD intrinsics: `simd_funnel_shl` and `simd_funnel_shr`

## `simd_funnel_shl`

```rust
pub const unsafe fn simd_funnel_shl<T>(a: T, b: T, shift: T) -> T
```

`std::intrinsics::simd::simd_funnel_shl`, also `core::intrinsics::simd::simd_funnel_shl`. Nightly-only: `core_intrinsics`.

Funnel Shifts vector left elementwise, with UB on overflow.

Concatenates `a` and `b` elementwise (with `a` in the most significant half),
creating a vector of the same length, but with each element being twice as
wide. Then shift this vector left elementwise by `shift`, shifting in zeros,
and extract the most significant half of each of the elements. If `a` and `b`
are the same, this is equivalent to an elementwise rotate left operation.

`T` must be a vector of integers.

### Safety

Each element of `shift` must be in `0..<int>::BITS`.

## `simd_funnel_shr`

```rust
pub const unsafe fn simd_funnel_shr<T>(a: T, b: T, shift: T) -> T
```

`std::intrinsics::simd::simd_funnel_shr`, also `core::intrinsics::simd::simd_funnel_shr`. Nightly-only: `core_intrinsics`.

Funnel Shifts vector right elementwise, with UB on overflow.

Concatenates `a` and `b` elementwise (with `a` in the most significant half),
creating a vector of the same length, but with each element being twice as
wide. Then shift this vector right elementwise by `shift`, shifting in zeros,
and extract the least significant half of each of the elements. If `a` and `b`
are the same, this is equivalent to an elementwise rotate right operation.

`T` must be a vector of integers.

### Safety

Each element of `shift` must be in `0..<int>::BITS`.

Source: [`simd`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/simd/mod.rs#L151).
