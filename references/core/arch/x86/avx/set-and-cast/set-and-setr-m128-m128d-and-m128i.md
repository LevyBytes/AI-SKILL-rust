# AVX: joining two 128-bit vectors with `_mm256_set_m128`, `_mm256_set_m128d`, `_mm256_set_m128i`, `_mm256_setr_m128`, `_mm256_setr_m128d` and `_mm256_setr_m128i`

AVX intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `set_m128`

```rust
/// Sets packed __m256 returned vector with the supplied values.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_set_m128)
#[target_feature(enable = "avx")]
pub fn _mm256_set_m128(hi: __m128, lo: __m128) -> __m256;
```

## `set_m128d`

```rust
/// Sets packed __m256d returned vector with the supplied values.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_set_m128d)
#[target_feature(enable = "avx")]
pub fn _mm256_set_m128d(hi: __m128d, lo: __m128d) -> __m256d;
```

## `set_m128i`

```rust
/// Sets packed __m256i returned vector with the supplied values.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_set_m128i)
#[target_feature(enable = "avx")]
pub fn _mm256_set_m128i(hi: __m128i, lo: __m128i) -> __m256i;
```

## `setr_m128`

```rust
/// Sets packed __m256 returned vector with the supplied values.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_setr_m128)
#[target_feature(enable = "avx")]
pub fn _mm256_setr_m128(lo: __m128, hi: __m128) -> __m256;
```

## `setr_m128d`

```rust
/// Sets packed __m256d returned vector with the supplied values.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_setr_m128d)
#[target_feature(enable = "avx")]
pub fn _mm256_setr_m128d(lo: __m128d, hi: __m128d) -> __m256d;
```

## `setr_m128i`

```rust
/// Sets packed __m256i returned vector with the supplied values.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_setr_m128i)
#[target_feature(enable = "avx")]
pub fn _mm256_setr_m128i(lo: __m128i, hi: __m128i) -> __m256i;
```

Source: [`avx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx.rs#L3109).
