# AVX2: gathering 32-bit integers by 64-bit offsets with `_mm256_i64gather_epi32`, `_mm256_mask_i64gather_epi32` and the 128-bit forms

AVX2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `i64gather_epi32`

```rust
/// Returns values from `slice` at offsets determined by `offsets * scale`,
/// where
/// `scale` should be 1, 2, 4 or 8.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_i64gather_epi32)
// Stable since 1.27.0
#[target_feature(enable = "avx2")]
pub unsafe fn _mm_i64gather_epi32(
    slice: *const i32,
    offsets: __m128i,
    const SCALE: i32,
) -> __m128i;

/// Returns values from `slice` at offsets determined by `offsets * scale`,
/// where
/// `scale` should be 1, 2, 4 or 8. If mask is set, load the value from `src` in
/// that position instead.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_mask_i64gather_epi32)
// Stable since 1.27.0
#[target_feature(enable = "avx2")]
pub unsafe fn _mm_mask_i64gather_epi32(
    src: __m128i,
    slice: *const i32,
    offsets: __m128i,
    mask: __m128i,
    const SCALE: i32,
) -> __m128i;
```

```rust
/// Returns values from `slice` at offsets determined by `offsets * scale`,
/// where
/// `scale` should be 1, 2, 4 or 8.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_i64gather_epi32)
// Stable since 1.27.0
#[target_feature(enable = "avx2")]
pub unsafe fn _mm256_i64gather_epi32(
    slice: *const i32,
    offsets: __m256i,
    const SCALE: i32,
) -> __m128i;

/// Returns values from `slice` at offsets determined by `offsets * scale`,
/// where
/// `scale` should be 1, 2, 4 or 8. If mask is set, load the value from `src` in
/// that position instead.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_mask_i64gather_epi32)
// Stable since 1.27.0
#[target_feature(enable = "avx2")]
pub unsafe fn _mm256_mask_i64gather_epi32(
    src: __m128i,
    slice: *const i32,
    offsets: __m256i,
    mask: __m128i,
    const SCALE: i32,
) -> __m128i;
```

Source: [`avx2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx2.rs#L1458).
