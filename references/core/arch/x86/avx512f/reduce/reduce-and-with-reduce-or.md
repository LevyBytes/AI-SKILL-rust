# AVX-512F: bitwise AND and OR of all lanes with `reduce_and_epi32`, `reduce_and_epi64`, `reduce_or_epi32` and `reduce_or_epi64`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `reduce_and_epi32`

```rust
/// Reduce the packed 32-bit integers in a by bitwise AND. Returns the bitwise AND of all elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_reduce_and_epi32&expand=4564)
#[target_feature(enable = "avx512f")]
pub fn _mm512_reduce_and_epi32(a: __m512i) -> i32;

/// Reduce the packed 32-bit integers in a by bitwise AND using mask k. Returns the bitwise AND of all active elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_reduce_and_epi32&expand=4563)
#[target_feature(enable = "avx512f")]
pub fn _mm512_mask_reduce_and_epi32(k: __mmask16, a: __m512i) -> i32;
```

## `reduce_and_epi64`

```rust
/// Reduce the packed 64-bit integers in a by bitwise AND. Returns the bitwise AND of all elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_reduce_and_epi64&expand=4566)
#[target_feature(enable = "avx512f")]
pub fn _mm512_reduce_and_epi64(a: __m512i) -> i64;

/// Reduce the packed 64-bit integers in a by addition using mask k. Returns the sum of all active elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_reduce_and_epi64&expand=4557)
#[target_feature(enable = "avx512f")]
pub fn _mm512_mask_reduce_and_epi64(k: __mmask8, a: __m512i) -> i64;
```

## `reduce_or_epi32`

```rust
/// Reduce the packed 32-bit integers in a by bitwise OR. Returns the bitwise OR of all elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_reduce_or_epi32&expand=4608)
#[target_feature(enable = "avx512f")]
pub fn _mm512_reduce_or_epi32(a: __m512i) -> i32;

/// Reduce the packed 32-bit integers in a by bitwise OR using mask k. Returns the bitwise OR of all active elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_reduce_or_epi32&expand=4607)
#[target_feature(enable = "avx512f")]
pub fn _mm512_mask_reduce_or_epi32(k: __mmask16, a: __m512i) -> i32;
```

## `reduce_or_epi64`

```rust
/// Reduce the packed 64-bit integers in a by bitwise OR. Returns the bitwise OR of all elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_reduce_or_epi64&expand=4610)
#[target_feature(enable = "avx512f")]
pub fn _mm512_reduce_or_epi64(a: __m512i) -> i64;

/// Reduce the packed 64-bit integers in a by bitwise OR using mask k. Returns the bitwise OR of all active elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_reduce_or_epi64&expand=4609)
#[target_feature(enable = "avx512f")]
pub fn _mm512_mask_reduce_or_epi64(k: __mmask8, a: __m512i) -> i64;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L35249).
