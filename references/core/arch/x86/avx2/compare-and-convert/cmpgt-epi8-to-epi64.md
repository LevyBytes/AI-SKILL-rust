# AVX2: integer greater-than with `_mm256_cmpgt_epi8`, `_mm256_cmpgt_epi16`, `_mm256_cmpgt_epi32` and `_mm256_cmpgt_epi64`

AVX2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `cmpgt_epi8`

```rust
/// Compares packed 8-bit integers in `a` and `b` for greater-than.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_cmpgt_epi8)
#[target_feature(enable = "avx2")]
pub fn _mm256_cmpgt_epi8(a: __m256i, b: __m256i) -> __m256i;
```

## `cmpgt_epi16`

```rust
/// Compares packed 16-bit integers in `a` and `b` for greater-than.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_cmpgt_epi16)
#[target_feature(enable = "avx2")]
pub fn _mm256_cmpgt_epi16(a: __m256i, b: __m256i) -> __m256i;
```

## `cmpgt_epi32`

```rust
/// Compares packed 32-bit integers in `a` and `b` for greater-than.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_cmpgt_epi32)
#[target_feature(enable = "avx2")]
pub fn _mm256_cmpgt_epi32(a: __m256i, b: __m256i) -> __m256i;
```

## `cmpgt_epi64`

```rust
/// Compares packed 64-bit integers in `a` and `b` for greater-than.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_cmpgt_epi64)
#[target_feature(enable = "avx2")]
pub fn _mm256_cmpgt_epi64(a: __m256i, b: __m256i) -> __m256i;
```

Source: [`avx2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx2.rs#L746).
