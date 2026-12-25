# AVX2: gathering floats by 32-bit offsets with `_mm256_i32gather_ps`, `_mm256_mask_i32gather_ps` and the 128-bit forms

AVX2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `i32gather_ps`

```rust
/// Returns values from `slice` at offsets determined by `offsets * scale`,
/// where
/// `scale` should be 1, 2, 4 or 8.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_i32gather_ps)
// Stable since 1.27.0
#[target_feature(enable = "avx2")]
pub unsafe fn _mm_i32gather_ps(
    slice: *const f32,
    offsets: __m128i,
    const SCALE: i32,
) -> __m128;

/// Returns values from `slice` at offsets determined by `offsets * scale`,
/// where
/// `scale` should be 1, 2, 4 or 8. If mask is set, load the value from `src` in
/// that position instead.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_mask_i32gather_ps)
// Stable since 1.27.0
#[target_feature(enable = "avx2")]
pub unsafe fn _mm_mask_i32gather_ps(
    src: __m128,
    slice: *const f32,
    offsets: __m128i,
    mask: __m128,
    const SCALE: i32,
) -> __m128;
```

```rust
/// Returns values from `slice` at offsets determined by `offsets * scale`,
/// where
/// `scale` should be 1, 2, 4 or 8.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_i32gather_ps)
// Stable since 1.27.0
#[target_feature(enable = "avx2")]
pub unsafe fn _mm256_i32gather_ps(
    slice: *const f32,
    offsets: __m256i,
    const SCALE: i32,
) -> __m256;

/// Returns values from `slice` at offsets determined by `offsets * scale`,
/// where
/// `scale` should be 1, 2, 4 or 8. If mask is set, load the value from `src` in
/// that position instead.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_mask_i32gather_ps)
// Stable since 1.27.0
#[target_feature(enable = "avx2")]
pub unsafe fn _mm256_mask_i32gather_ps(
    src: __m256,
    slice: *const f32,
    offsets: __m256i,
    mask: __m256,
    const SCALE: i32,
) -> __m256;
```

Source: [`avx2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx2.rs#L1189).
