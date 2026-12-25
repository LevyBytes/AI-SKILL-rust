# AVX-512F: all-zero 512-bit vectors with `setzero`, `setzero_si512`, `setzero_epi32`, `setzero_ps` and `setzero_pd`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `setzero`

```rust
/// Return vector of type `__m512` with all elements set to zero.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_setzero&expand=5014)
#[target_feature(enable = "avx512f")]
pub fn _mm512_setzero() -> __m512;
```

## `setzero_si512`

```rust
/// Returns vector of type `__m512i` with all elements set to zero.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_setzero_si512&expand=5024)
#[target_feature(enable = "avx512f")]
pub fn _mm512_setzero_si512() -> __m512i;
```

## `setzero_epi32`

```rust
/// Return vector of type `__m512i` with all elements set to zero.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_setzero_epi32&expand=5015)
#[target_feature(enable = "avx512f")]
pub fn _mm512_setzero_epi32() -> __m512i;
```

## `setzero_ps`

```rust
/// Returns vector of type `__m512` with all elements set to zero.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_setzero_ps&expand=5021)
#[target_feature(enable = "avx512f")]
pub fn _mm512_setzero_ps() -> __m512;
```

## `setzero_pd`

```rust
/// Returns vector of type `__m512d` with all elements set to zero.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_setzero_pd&expand=5018)
#[target_feature(enable = "avx512f")]
pub fn _mm512_setzero_pd() -> __m512d;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L16787).
