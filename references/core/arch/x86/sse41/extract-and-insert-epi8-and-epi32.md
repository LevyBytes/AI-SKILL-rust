# SSE4.1: one integer lane with `_mm_extract_epi8`, `_mm_extract_epi32`, `_mm_insert_epi8` and `_mm_insert_epi32`

SSE4.1 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `extract_epi8`

```rust
/// Extracts an 8-bit integer from `a`, selected with `IMM8`. Returns a 32-bit
/// integer containing the zero-extended integer data.
///
/// See [LLVM commit D20468](https://reviews.llvm.org/D20468).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_extract_epi8)
#[target_feature(enable = "sse4.1")]
pub fn _mm_extract_epi8(a: __m128i, const IMM8: i32) -> i32;
```

## `extract_epi32`

```rust
/// Extracts an 32-bit integer from `a` selected with `IMM8`
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_extract_epi32)
#[target_feature(enable = "sse4.1")]
pub fn _mm_extract_epi32(a: __m128i, const IMM8: i32) -> i32;
```

## `insert_epi8`

```rust
/// Returns a copy of `a` with the 8-bit integer from `i` inserted at a
/// location specified by `IMM8`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_insert_epi8)
#[target_feature(enable = "sse4.1")]
pub fn _mm_insert_epi8(a: __m128i, i: i32, const IMM8: i32) -> __m128i;
```

## `insert_epi32`

```rust
/// Returns a copy of `a` with the 32-bit integer from `i` inserted at a
/// location specified by `IMM8`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_insert_epi32)
#[target_feature(enable = "sse4.1")]
pub fn _mm_insert_epi32(a: __m128i, i: i32, const IMM8: i32) -> __m128i;
```

Source: [`sse41.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse41.rs#L234).
