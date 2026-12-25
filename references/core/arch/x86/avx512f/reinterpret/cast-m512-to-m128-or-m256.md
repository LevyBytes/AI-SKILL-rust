# AVX-512F: casting to the low 128 or 256 bits with `castps512_ps128`, `castps512_ps256`, `castpd512_pd128`, `castpd512_pd256`, `castsi512_si128` and `castsi512_si256`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `castps512_ps128`

```rust
/// Cast vector of type __m512 to type __m128. This intrinsic is only used for compilation and does not generate any instructions, thus it has zero latency.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_castps512_ps128&expand=624)
#[target_feature(enable = "avx512f")]
pub fn _mm512_castps512_ps128(a: __m512) -> __m128;
```

## `castps512_ps256`

```rust
/// Cast vector of type __m512 to type __m256. This intrinsic is only used for compilation and does not generate any instructions, thus it has zero latency.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_castps512_ps256&expand=625)
#[target_feature(enable = "avx512f")]
pub fn _mm512_castps512_ps256(a: __m512) -> __m256;
```

## `castpd512_pd128`

```rust
/// Cast vector of type __m512d to type __m128d. This intrinsic is only used for compilation and does not generate any instructions, thus it has zero latency.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_castpd512_pd128&expand=612)
#[target_feature(enable = "avx512f")]
pub fn _mm512_castpd512_pd128(a: __m512d) -> __m128d;
```

## `castpd512_pd256`

```rust
/// Cast vector of type __m512d to type __m256d. This intrinsic is only used for compilation and does not generate any instructions, thus it has zero latency.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_castpd512_pd256&expand=613)
#[target_feature(enable = "avx512f")]
pub fn _mm512_castpd512_pd256(a: __m512d) -> __m256d;
```

## `castsi512_si128`

```rust
/// Cast vector of type __m512i to type __m128i. This intrinsic is only used for compilation and does not generate any instructions, thus it has zero latency.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_castsi512_si128&expand=636)
#[target_feature(enable = "avx512f")]
pub fn _mm512_castsi512_si128(a: __m512i) -> __m128i;
```

## `castsi512_si256`

```rust
/// Cast vector of type __m512i to type __m256i. This intrinsic is only used for compilation and does not generate any instructions, thus it has zero latency.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_castsi512_si256&expand=637)
#[target_feature(enable = "avx512f")]
pub fn _mm512_castsi512_si256(a: __m512i) -> __m256i;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L27790).
