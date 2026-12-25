# AVX-512F: largest integer lane with `reduce_max_epi32`, `reduce_max_epu32`, `reduce_max_epi64` and `reduce_max_epu64`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `reduce_max_epi32`

```rust
/// Reduce the packed signed 32-bit integers in a by maximum. Returns the maximum of all elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_reduce_max_epi32&expand=4576)
#[target_feature(enable = "avx512f")]
pub fn _mm512_reduce_max_epi32(a: __m512i) -> i32;

/// Reduce the packed signed 32-bit integers in a by maximum using mask k. Returns the maximum of all active elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_reduce_max_epi32&expand=4575)
#[target_feature(enable = "avx512f")]
pub fn _mm512_mask_reduce_max_epi32(k: __mmask16, a: __m512i) -> i32;
```

## `reduce_max_epu32`

```rust
/// Reduce the packed unsigned 32-bit integers in a by maximum. Returns the maximum of all elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_reduce_max_epu32&expand=4580)
#[target_feature(enable = "avx512f")]
pub fn _mm512_reduce_max_epu32(a: __m512i) -> u32;

/// Reduce the packed unsigned 32-bit integers in a by maximum using mask k. Returns the maximum of all active elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_reduce_max_epu32&expand=4579)
#[target_feature(enable = "avx512f")]
pub fn _mm512_mask_reduce_max_epu32(k: __mmask16, a: __m512i) -> u32;
```

## `reduce_max_epi64`

```rust
/// Reduce the packed signed 64-bit integers in a by maximum. Returns the maximum of all elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_reduce_max_epi64&expand=4578)
#[target_feature(enable = "avx512f")]
pub fn _mm512_reduce_max_epi64(a: __m512i) -> i64;

/// Reduce the packed signed 64-bit integers in a by maximum using mask k. Returns the maximum of all active elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_reduce_max_epi64&expand=4577)
#[target_feature(enable = "avx512f")]
pub fn _mm512_mask_reduce_max_epi64(k: __mmask8, a: __m512i) -> i64;
```

## `reduce_max_epu64`

```rust
/// Reduce the packed unsigned 64-bit integers in a by maximum. Returns the maximum of all elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_reduce_max_epu64&expand=4582)
#[target_feature(enable = "avx512f")]
pub fn _mm512_reduce_max_epu64(a: __m512i) -> u64;

/// Reduce the packed unsigned 64-bit integers in a by maximum using mask k. Returns the maximum of all active elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_reduce_max_epu64&expand=4581)
#[target_feature(enable = "avx512f")]
pub fn _mm512_mask_reduce_max_epu64(k: __mmask8, a: __m512i) -> u64;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L34945).
