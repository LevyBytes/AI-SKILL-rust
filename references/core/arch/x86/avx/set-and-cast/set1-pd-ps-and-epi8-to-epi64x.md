# AVX: broadcasting a scalar with `_mm256_set1_pd`, `_mm256_set1_ps`, `_mm256_set1_epi8`, `_mm256_set1_epi16`, `_mm256_set1_epi32` and `_mm256_set1_epi64x`

AVX intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `set1_pd`

```rust
/// Broadcasts double-precision (64-bit) floating-point value `a` to all
/// elements of returned vector.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_set1_pd)
#[target_feature(enable = "avx")]
pub fn _mm256_set1_pd(a: f64) -> __m256d;
```

## `set1_ps`

```rust
/// Broadcasts single-precision (32-bit) floating-point value `a` to all
/// elements of returned vector.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_set1_ps)
#[target_feature(enable = "avx")]
pub fn _mm256_set1_ps(a: f32) -> __m256;
```

## `set1_epi8`

```rust
/// Broadcasts 8-bit integer `a` to all elements of returned vector.
/// This intrinsic may generate the `vpbroadcastb`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_set1_epi8)
#[target_feature(enable = "avx")]
pub fn _mm256_set1_epi8(a: i8) -> __m256i;
```

## `set1_epi16`

```rust
/// Broadcasts 16-bit integer `a` to all elements of returned vector.
/// This intrinsic may generate the `vpbroadcastw`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_set1_epi16)
#[target_feature(enable = "avx")]
pub fn _mm256_set1_epi16(a: i16) -> __m256i;
```

## `set1_epi32`

```rust
/// Broadcasts 32-bit integer `a` to all elements of returned vector.
/// This intrinsic may generate the `vpbroadcastd`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_set1_epi32)
#[target_feature(enable = "avx")]
pub fn _mm256_set1_epi32(a: i32) -> __m256i;
```

## `set1_epi64x`

```rust
/// Broadcasts 64-bit integer `a` to all elements of returned vector.
/// This intrinsic may generate the `vpbroadcastq`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_set1_epi64x)
#[target_feature(enable = "avx")]
pub fn _mm256_set1_epi64x(a: i64) -> __m256i;
```

Source: [`avx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx.rs#L2753).
