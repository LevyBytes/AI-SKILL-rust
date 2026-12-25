# SIMD intrinsics: `simd_bswap` and `simd_bitreverse`

## `simd_bswap`

```rust
pub const unsafe fn simd_bswap<T>(x: T) -> T
```

`std::intrinsics::simd::simd_bswap`, also `core::intrinsics::simd::simd_bswap`. Nightly-only: `core_intrinsics`.

Swaps bytes of each element.

`T` must be a vector of integers.

## `simd_bitreverse`

```rust
pub const unsafe fn simd_bitreverse<T>(x: T) -> T
```

`std::intrinsics::simd::simd_bitreverse`, also `core::intrinsics::simd::simd_bitreverse`. Nightly-only: `core_intrinsics`.

Reverses bits of each element.

`T` must be a vector of integers.

Source: [`simd`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/simd/mod.rs#L703).
