# AVX: one integer lane with `_mm256_insert_epi8`, `_mm256_insert_epi16`, `_mm256_insert_epi32` and `_mm256_extract_epi32`

AVX intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `insert_epi8`

```rust
/// Copies `a` to result, and inserts the 8-bit integer `i` into result
/// at the location specified by `index`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_insert_epi8)
#[target_feature(enable = "avx")]
pub fn _mm256_insert_epi8(a: __m256i, i: i8, const INDEX: i32) -> __m256i;
```

## `insert_epi16`

```rust
/// Copies `a` to result, and inserts the 16-bit integer `i` into result
/// at the location specified by `index`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_insert_epi16)
#[target_feature(enable = "avx")]
pub fn _mm256_insert_epi16(a: __m256i, i: i16, const INDEX: i32) -> __m256i;
```

## `insert_epi32`

```rust
/// Copies `a` to result, and inserts the 32-bit integer `i` into result
/// at the location specified by `index`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_insert_epi32)
#[target_feature(enable = "avx")]
pub fn _mm256_insert_epi32(a: __m256i, i: i32, const INDEX: i32) -> __m256i;
```

## `extract_epi32`

```rust
/// Extracts a 32-bit integer from `a`, selected with `INDEX`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_extract_epi32)
#[target_feature(enable = "avx")]
pub fn _mm256_extract_epi32(a: __m256i, const INDEX: i32) -> i32;
```

Source: [`avx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx.rs#L1501).
