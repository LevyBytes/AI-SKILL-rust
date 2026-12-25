# AVX-512F: multiplying all lanes with `reduce_mul_epi32`, `reduce_mul_epi64`, `reduce_mul_ps` and `reduce_mul_pd`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `reduce_mul_epi32`

```rust
/// Reduce the packed 32-bit integers in a by multiplication. Returns the product of all elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_reduce_mul_epi32&expand=4600)
#[target_feature(enable = "avx512f")]
pub fn _mm512_reduce_mul_epi32(a: __m512i) -> i32;

/// Reduce the packed 32-bit integers in a by multiplication using mask k. Returns the product of all active elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_reduce_mul_epi32&expand=4599)
#[target_feature(enable = "avx512f")]
pub fn _mm512_mask_reduce_mul_epi32(k: __mmask16, a: __m512i) -> i32;
```

## `reduce_mul_epi64`

```rust
/// Reduce the packed 64-bit integers in a by multiplication. Returns the product of all elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_reduce_mul_epi64&expand=4602)
#[target_feature(enable = "avx512f")]
pub fn _mm512_reduce_mul_epi64(a: __m512i) -> i64;

/// Reduce the packed 64-bit integers in a by multiplication using mask k. Returns the product of all active elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_reduce_mul_epi64&expand=4601)
#[target_feature(enable = "avx512f")]
pub fn _mm512_mask_reduce_mul_epi64(k: __mmask8, a: __m512i) -> i64;
```

## `reduce_mul_ps`

```rust
/// Reduce the packed single-precision (32-bit) floating-point elements in a by multiplication. Returns the product of all elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_reduce_mul_ps&expand=4606)
#[target_feature(enable = "avx512f")]
pub fn _mm512_reduce_mul_ps(a: __m512) -> f32;

/// Reduce the packed single-precision (32-bit) floating-point elements in a by multiplication using mask k. Returns the product of all active elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_reduce_mul_ps&expand=4605)
#[target_feature(enable = "avx512f")]
pub fn _mm512_mask_reduce_mul_ps(k: __mmask16, a: __m512) -> f32;
```

## `reduce_mul_pd`

```rust
/// Reduce the packed double-precision (64-bit) floating-point elements in a by multiplication. Returns the product of all elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_reduce_mul_pd&expand=4604)
#[target_feature(enable = "avx512f")]
pub fn _mm512_reduce_mul_pd(a: __m512d) -> f64;

/// Reduce the packed double-precision (64-bit) floating-point elements in a by multiplication using mask k. Returns the product of all active elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_reduce_mul_pd&expand=4603)
#[target_feature(enable = "avx512f")]
pub fn _mm512_mask_reduce_mul_pd(k: __mmask8, a: __m512d) -> f64;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L34831).
