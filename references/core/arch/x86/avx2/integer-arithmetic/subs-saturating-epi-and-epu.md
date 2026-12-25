# AVX2: saturating subtraction with `_mm256_subs_epi8`, `_mm256_subs_epi16`, `_mm256_subs_epu8` and `_mm256_subs_epu16`

AVX2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `subs_epi8`

```rust
/// Subtract packed 8-bit integers in `b` from packed 8-bit integers in
/// `a` using saturation.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_subs_epi8)
#[target_feature(enable = "avx2")]
pub fn _mm256_subs_epi8(a: __m256i, b: __m256i) -> __m256i;
```

## `subs_epi16`

```rust
/// Subtract packed 16-bit integers in `b` from packed 16-bit integers in
/// `a` using saturation.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_subs_epi16)
#[target_feature(enable = "avx2")]
pub fn _mm256_subs_epi16(a: __m256i, b: __m256i) -> __m256i;
```

## `subs_epu8`

```rust
/// Subtract packed unsigned 8-bit integers in `b` from packed 8-bit
/// integers in `a` using saturation.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_subs_epu8)
#[target_feature(enable = "avx2")]
pub fn _mm256_subs_epu8(a: __m256i, b: __m256i) -> __m256i;
```

## `subs_epu16`

```rust
/// Subtract packed unsigned 16-bit integers in `b` from packed 16-bit
/// integers in `a` using saturation.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_subs_epu16)
#[target_feature(enable = "avx2")]
pub fn _mm256_subs_epu16(a: __m256i, b: __m256i) -> __m256i;
```

Source: [`avx2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx2.rs#L3309).
