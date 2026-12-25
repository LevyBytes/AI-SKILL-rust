# SSE4.2: flags for implicit-length string compares, `_mm_cmpistrz`, `_mm_cmpistrc`, `_mm_cmpistrs`, `_mm_cmpistro` and `_mm_cmpistra`

SSE4.2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0 unless an entry says otherwise.

## `cmpistrz`

```rust
/// Compares packed strings with implicit lengths in `a` and `b` using the
/// control in `IMM8`, and return `1` if any character in `b` was null.
/// and `0` otherwise.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmpistrz)
#[target_feature(enable = "sse4.2")]
pub fn _mm_cmpistrz(a: __m128i, b: __m128i, const IMM8: i32) -> i32;
```

## `cmpistrc`

```rust
/// Compares packed strings with implicit lengths in `a` and `b` using the
/// control in `IMM8`, and return `1` if the resulting mask was non-zero,
/// and `0` otherwise.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmpistrc)
#[target_feature(enable = "sse4.2")]
pub fn _mm_cmpistrc(a: __m128i, b: __m128i, const IMM8: i32) -> i32;
```

## `cmpistrs`

```rust
/// Compares packed strings with implicit lengths in `a` and `b` using the
/// control in `IMM8`, and returns `1` if any character in `a` was null,
/// and `0` otherwise.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmpistrs)
#[target_feature(enable = "sse4.2")]
pub fn _mm_cmpistrs(a: __m128i, b: __m128i, const IMM8: i32) -> i32;
```

## `cmpistro`

```rust
/// Compares packed strings with implicit lengths in `a` and `b` using the
/// control in `IMM8`, and return bit `0` of the resulting bit mask.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmpistro)
#[target_feature(enable = "sse4.2")]
pub fn _mm_cmpistro(a: __m128i, b: __m128i, const IMM8: i32) -> i32;
```

## `cmpistra`

```rust
/// Compares packed strings with implicit lengths in `a` and `b` using the
/// control in `IMM8`, and return `1` if `b` did not contain a null
/// character and the resulting mask was zero, and `0` otherwise.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmpistra)
#[target_feature(enable = "sse4.2")]
pub fn _mm_cmpistra(a: __m128i, b: __m128i, const IMM8: i32) -> i32;
```

Source: [`sse42.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse42.rs#L279).
