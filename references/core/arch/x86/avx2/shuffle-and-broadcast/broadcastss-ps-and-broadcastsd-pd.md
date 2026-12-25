# AVX2: repeating the lowest float with `_mm256_broadcastss_ps` and `_mm256_broadcastsd_pd`, and the 128-bit forms

AVX2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `broadcastss_ps`

```rust
/// Broadcasts the low single-precision (32-bit) floating-point element
/// from `a` to all elements of the 128-bit returned value.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_broadcastss_ps)
#[target_feature(enable = "avx2")]
pub fn _mm_broadcastss_ps(a: __m128) -> __m128;

/// Broadcasts the low single-precision (32-bit) floating-point element
/// from `a` to all elements of the 256-bit returned value.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_broadcastss_ps)
#[target_feature(enable = "avx2")]
pub fn _mm256_broadcastss_ps(a: __m128) -> __m256;
```

## `broadcastsd_pd`

```rust
/// Broadcasts the low double-precision (64-bit) floating-point element
/// from `a` to all elements of the 128-bit returned value.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_broadcastsd_pd)
#[target_feature(enable = "avx2")]
pub fn _mm_broadcastsd_pd(a: __m128d) -> __m128d;

/// Broadcasts the low double-precision (64-bit) floating-point element
/// from `a` to all elements of the 256-bit returned value.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_broadcastsd_pd)
#[target_feature(enable = "avx2")]
pub fn _mm256_broadcastsd_pd(a: __m128d) -> __m256d;
```

Source: [`avx2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx2.rs#L605).
