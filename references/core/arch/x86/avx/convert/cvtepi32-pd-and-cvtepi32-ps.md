# AVX: packed `i32` to floats with `_mm256_cvtepi32_pd` and `_mm256_cvtepi32_ps`

AVX intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `cvtepi32_pd`

```rust
/// Converts packed 32-bit integers in `a` to packed double-precision (64-bit)
/// floating-point elements.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_cvtepi32_pd)
#[target_feature(enable = "avx")]
pub fn _mm256_cvtepi32_pd(a: __m128i) -> __m256d;
```

## `cvtepi32_ps`

```rust
/// Converts packed 32-bit integers in `a` to packed single-precision (32-bit)
/// floating-point elements.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_cvtepi32_ps)
#[target_feature(enable = "avx")]
pub fn _mm256_cvtepi32_ps(a: __m256i) -> __m256;
```

Source: [`avx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx.rs#L917).
