# SSE4.1 and AVX: one 64-bit lane with `_mm_extract_epi64`, `_mm_insert_epi64`, `_mm256_extract_epi64` and `_mm256_insert_epi64`

## `_mm_extract_epi64`

```rust
/// Extracts an 64-bit integer from `a` selected with `IMM1`
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_extract_epi64)
#[target_feature(enable = "sse4.1")]
pub fn _mm_extract_epi64(a: __m128i, const IMM1: i32) -> i64;
```

SSE4.1 intrinsics, `std::arch::x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86`.

## `_mm_insert_epi64`

```rust
/// Returns a copy of `a` with the 64-bit integer from `i` inserted at a
/// location specified by `IMM1`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_insert_epi64)
#[target_feature(enable = "sse4.1")]
pub fn _mm_insert_epi64(a: __m128i, i: i64, const IMM1: i32) -> __m128i;
```

## `_mm256_insert_epi64`

```rust
/// Copies `a` to result, and insert the 64-bit integer `i` into result
/// at the location specified by `index`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_insert_epi64)
#[target_feature(enable = "avx")]
pub fn _mm256_insert_epi64(a: __m256i, i: i64, const INDEX: i32) -> __m256i;
```

AVX intrinsics, `std::arch::x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86`.

## `_mm256_extract_epi64`

```rust
/// Extracts a 64-bit integer from `a`, selected with `INDEX`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_extract_epi64)
#[target_feature(enable = "avx")]
pub fn _mm256_extract_epi64(a: __m256i, const INDEX: i32) -> i64;
```

Source: [`sse41.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86_64/sse41.rs#L17), [`avx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86_64/avx.rs).
