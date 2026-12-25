# AVX2: adding packed integers with `_mm256_add_epi8`, `_mm256_add_epi16`, `_mm256_add_epi32` and `_mm256_add_epi64`

AVX2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `add_epi8`

```rust
/// Adds packed 8-bit integers in `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_add_epi8)
#[target_feature(enable = "avx2")]
pub fn _mm256_add_epi8(a: __m256i, b: __m256i) -> __m256i;
```

## `add_epi16`

```rust
/// Adds packed 16-bit integers in `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_add_epi16)
#[target_feature(enable = "avx2")]
pub fn _mm256_add_epi16(a: __m256i, b: __m256i) -> __m256i;
```

## `add_epi32`

```rust
/// Adds packed 32-bit integers in `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_add_epi32)
#[target_feature(enable = "avx2")]
pub fn _mm256_add_epi32(a: __m256i, b: __m256i) -> __m256i;
```

## `add_epi64`

```rust
/// Adds packed 64-bit integers in `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_add_epi64)
#[target_feature(enable = "avx2")]
pub fn _mm256_add_epi64(a: __m256i, b: __m256i) -> __m256i;
```

Source: [`avx2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx2.rs#L119).
