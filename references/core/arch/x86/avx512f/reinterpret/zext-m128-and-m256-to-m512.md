# AVX-512F: extending to 512 bits with zeros by `zextps128_ps512`, `zextps256_ps512`, `zextpd128_pd512`, `zextpd256_pd512`, `zextsi128_si512` and `zextsi256_si512`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `zextps128_ps512`

```rust
/// Cast vector of type __m128 to type __m512; the upper 384 bits of the result are zeroed. This intrinsic is only used for compilation and does not generate any instructions, thus it has zero latency.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_zextps128_ps512&expand=6196)
#[target_feature(enable = "avx512f")]
pub fn _mm512_zextps128_ps512(a: __m128) -> __m512;
```

## `zextps256_ps512`

```rust
/// Cast vector of type __m256 to type __m512; the upper 256 bits of the result are zeroed. This intrinsic is only used for compilation and does not generate any instructions, thus it has zero latency.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_zextps256_ps512&expand=6197)
#[target_feature(enable = "avx512f")]
pub fn _mm512_zextps256_ps512(a: __m256) -> __m512;
```

## `zextpd128_pd512`

```rust
/// Cast vector of type __m128d to type __m512d; the upper 384 bits of the result are zeroed. This intrinsic is only used for compilation and does not generate any instructions, thus it has zero latency.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_zextpd128_pd512&expand=6193)
#[target_feature(enable = "avx512f")]
pub fn _mm512_zextpd128_pd512(a: __m128d) -> __m512d;
```

## `zextpd256_pd512`

```rust
/// Cast vector of type __m256d to type __m512d; the upper 256 bits of the result are zeroed. This intrinsic is only used for compilation and does not generate any instructions, thus it has zero latency.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_zextpd256_pd512&expand=6194)
#[target_feature(enable = "avx512f")]
pub fn _mm512_zextpd256_pd512(a: __m256d) -> __m512d;
```

## `zextsi128_si512`

```rust
/// Cast vector of type __m128i to type __m512i; the upper 384 bits of the result are zeroed. This intrinsic is only used for compilation and does not generate any instructions, thus it has zero latency.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_zextsi128_si512&expand=6199)
#[target_feature(enable = "avx512f")]
pub fn _mm512_zextsi128_si512(a: __m128i) -> __m512i;
```

## `zextsi256_si512`

```rust
/// Cast vector of type __m256i to type __m512i; the upper 256 bits of the result are zeroed. This intrinsic is only used for compilation and does not generate any instructions, thus it has zero latency.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_zextsi256_si512&expand=6200)
#[target_feature(enable = "avx512f")]
pub fn _mm512_zextsi256_si512(a: __m256i) -> __m512i;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L27756).
