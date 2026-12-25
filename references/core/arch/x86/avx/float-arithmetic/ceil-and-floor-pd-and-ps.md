# AVX: rounding up or down with `_mm256_ceil_pd`, `_mm256_ceil_ps`, `_mm256_floor_pd` and `_mm256_floor_ps`

AVX intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `ceil_pd`

```rust
/// Rounds packed double-precision (64-bit) floating point elements in `a`
/// toward positive infinity.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_ceil_pd)
#[target_feature(enable = "avx")]
pub fn _mm256_ceil_pd(a: __m256d) -> __m256d;
```

## `ceil_ps`

```rust
/// Rounds packed single-precision (32-bit) floating point elements in `a`
/// toward positive infinity.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_ceil_ps)
#[target_feature(enable = "avx")]
pub fn _mm256_ceil_ps(a: __m256) -> __m256;
```

## `floor_pd`

```rust
/// Rounds packed double-precision (64-bit) floating point elements in `a`
/// toward negative infinity.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_floor_pd)
#[target_feature(enable = "avx")]
pub fn _mm256_floor_pd(a: __m256d) -> __m256d;
```

## `floor_ps`

```rust
/// Rounds packed single-precision (32-bit) floating point elements in `a`
/// toward negative infinity.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_floor_ps)
#[target_feature(enable = "avx")]
pub fn _mm256_floor_ps(a: __m256) -> __m256;
```

Source: [`avx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx.rs#L408).
