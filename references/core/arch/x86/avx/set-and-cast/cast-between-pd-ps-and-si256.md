# AVX: reinterpreting vectors with `_mm256_castpd_ps`, `_mm256_castpd_si256`, `_mm256_castps_pd`, `_mm256_castps_si256`, `_mm256_castsi256_pd` and `_mm256_castsi256_ps`

AVX intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `castpd_ps`

```rust
/// Cast vector of type __m256d to type __m256.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_castpd_ps)
#[target_feature(enable = "avx")]
pub fn _mm256_castpd_ps(a: __m256d) -> __m256;
```

## `castpd_si256`

```rust
/// Casts vector of type __m256d to type __m256i.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_castpd_si256)
#[target_feature(enable = "avx")]
pub fn _mm256_castpd_si256(a: __m256d) -> __m256i;
```

## `castps_pd`

```rust
/// Cast vector of type __m256 to type __m256d.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_castps_pd)
#[target_feature(enable = "avx")]
pub fn _mm256_castps_pd(a: __m256) -> __m256d;
```

## `castps_si256`

```rust
/// Casts vector of type __m256 to type __m256i.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_castps_si256)
#[target_feature(enable = "avx")]
pub fn _mm256_castps_si256(a: __m256) -> __m256i;
```

## `castsi256_pd`

```rust
/// Casts vector of type __m256i to type __m256d.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_castsi256_pd)
#[target_feature(enable = "avx")]
pub fn _mm256_castsi256_pd(a: __m256i) -> __m256d;
```

## `castsi256_ps`

```rust
/// Casts vector of type __m256i to type __m256.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_castsi256_ps)
#[target_feature(enable = "avx")]
pub fn _mm256_castsi256_ps(a: __m256i) -> __m256;
```

Source: [`avx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx.rs#L2835).
