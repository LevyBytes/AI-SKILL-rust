# AVX-512F: casting between 512-bit vector types with `castps_pd`, `castps_si512`, `castpd_ps`, `castpd_si512`, `castsi512_ps` and `castsi512_pd`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `castps_pd`

```rust
/// Cast vector of type __m512 to type __m512d. This intrinsic is only used for compilation and does not generate any instructions, thus it has zero latency.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_castps_pd&expand=616)
#[target_feature(enable = "avx512f")]
pub fn _mm512_castps_pd(a: __m512) -> __m512d;
```

## `castps_si512`

```rust
/// Cast vector of type __m512 to type __m512i. This intrinsic is only used for compilation and does not generate any instructions, thus it has zero latency.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_castps_si512&expand=619)
#[target_feature(enable = "avx512f")]
pub fn _mm512_castps_si512(a: __m512) -> __m512i;
```

## `castpd_ps`

```rust
/// Cast vector of type __m512d to type __m512. This intrinsic is only used for compilation and does not generate any instructions, thus it has zero latency.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_castpd_ps&expand=604)
#[target_feature(enable = "avx512f")]
pub fn _mm512_castpd_ps(a: __m512d) -> __m512;
```

## `castpd_si512`

```rust
/// Cast vector of type __m512d to type __m512i. This intrinsic is only used for compilation and does not generate any instructions, thus it has zero latency.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_castpd_si512&expand=607)
#[target_feature(enable = "avx512f")]
pub fn _mm512_castpd_si512(a: __m512d) -> __m512i;
```

## `castsi512_ps`

```rust
/// Cast vector of type __m512i to type __m512. This intrinsic is only used for compilation and does not generate any instructions, thus it has zero latency.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_castsi512_ps&expand=635)
#[target_feature(enable = "avx512f")]
pub fn _mm512_castsi512_ps(a: __m512i) -> __m512;
```

## `castsi512_pd`

```rust
/// Cast vector of type __m512i to type __m512d. This intrinsic is only used for compilation and does not generate any instructions, thus it has zero latency.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_castsi512_pd&expand=634)
#[target_feature(enable = "avx512f")]
pub fn _mm512_castsi512_pd(a: __m512i) -> __m512d;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L27812).
