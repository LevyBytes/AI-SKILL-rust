# AVX: widening with a zeroed upper half, `_mm256_zextps128_ps256`, `_mm256_zextpd128_pd256` and `_mm256_zextsi128_si256`

AVX intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `zextps128_ps256`

```rust
/// Constructs a 256-bit floating-point vector of `[8 x float]` from a
/// 128-bit floating-point vector of `[4 x float]`. The lower 128 bits contain
/// the value of the source vector. The upper 128 bits are set to zero.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_zextps128_ps256)
#[target_feature(enable = "avx")]
pub fn _mm256_zextps128_ps256(a: __m128) -> __m256;
```

## `zextpd128_pd256`

```rust
/// Constructs a 256-bit floating-point vector of `[4 x double]` from a
/// 128-bit floating-point vector of `[2 x double]`. The lower 128 bits
/// contain the value of the source vector. The upper 128 bits are set
/// to zero.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_zextpd128_pd256)
#[target_feature(enable = "avx")]
pub fn _mm256_zextpd128_pd256(a: __m128d) -> __m256d;
```

## `zextsi128_si256`

```rust
/// Constructs a 256-bit integer vector from a 128-bit integer vector.
/// The lower 128 bits contain the value of the source vector. The upper
/// 128 bits are set to zero.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_zextsi128_si256)
#[target_feature(enable = "avx")]
pub fn _mm256_zextsi128_si256(a: __m128i) -> __m256i;
```

Source: [`avx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx.rs#L3017).
