# SSE4.2: flags for explicit-length string compares, `_mm_cmpestrz`, `_mm_cmpestrc`, `_mm_cmpestrs`, `_mm_cmpestro` and `_mm_cmpestra`

SSE4.2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0 unless an entry says otherwise.

## `cmpestrz`

```rust
/// Compares packed strings in `a` and `b` with lengths `la` and `lb`
/// using the control in `IMM8`, and return `1` if any character in
/// `b` was null, and `0` otherwise.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmpestrz)
#[target_feature(enable = "sse4.2")]
pub fn _mm_cmpestrz(a: __m128i, la: i32, b: __m128i, lb: i32, const IMM8: i32) -> i32;
```

## `cmpestrc`

```rust
/// Compares packed strings in `a` and `b` with lengths `la` and `lb`
/// using the control in `IMM8`, and return `1` if the resulting mask
/// was non-zero, and `0` otherwise.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmpestrc)
#[target_feature(enable = "sse4.2")]
pub fn _mm_cmpestrc(a: __m128i, la: i32, b: __m128i, lb: i32, const IMM8: i32) -> i32;
```

## `cmpestrs`

```rust
/// Compares packed strings in `a` and `b` with lengths `la` and `lb`
/// using the control in `IMM8`, and return `1` if any character in
/// a was null, and `0` otherwise.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmpestrs)
#[target_feature(enable = "sse4.2")]
pub fn _mm_cmpestrs(a: __m128i, la: i32, b: __m128i, lb: i32, const IMM8: i32) -> i32;
```

## `cmpestro`

```rust
/// Compares packed strings in `a` and `b` with lengths `la` and `lb`
/// using the control in `IMM8`, and return bit `0` of the resulting
/// bit mask.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmpestro)
#[target_feature(enable = "sse4.2")]
pub fn _mm_cmpestro(a: __m128i, la: i32, b: __m128i, lb: i32, const IMM8: i32) -> i32;
```

## `cmpestra`

```rust
/// Compares packed strings in `a` and `b` with lengths `la` and `lb`
/// using the control in `IMM8`, and return `1` if `b` did not
/// contain a null character and the resulting mask was zero, and `0`
/// otherwise.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmpestra)
#[target_feature(enable = "sse4.2")]
pub fn _mm_cmpestra(a: __m128i, la: i32, b: __m128i, lb: i32, const IMM8: i32) -> i32;
```

Source: [`sse42.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse42.rs#L456).
