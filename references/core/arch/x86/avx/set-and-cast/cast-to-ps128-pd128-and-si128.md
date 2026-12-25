# AVX: taking the lower half with `_mm256_castps256_ps128`, `_mm256_castpd256_pd128` and `_mm256_castsi256_si128`

AVX intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `castps256_ps128`

```rust
/// Casts vector of type __m256 to type __m128.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_castps256_ps128)
#[target_feature(enable = "avx")]
pub fn _mm256_castps256_ps128(a: __m256) -> __m128;
```

## `castpd256_pd128`

```rust
/// Casts vector of type __m256d to type __m128d.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_castpd256_pd128)
#[target_feature(enable = "avx")]
pub fn _mm256_castpd256_pd128(a: __m256d) -> __m128d;
```

## `castsi256_si128`

```rust
/// Casts vector of type __m256i to type __m128i.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_castsi256_si128)
#[target_feature(enable = "avx")]
pub fn _mm256_castsi256_si128(a: __m256i) -> __m128i;
```

Source: [`avx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx.rs#L2913).
