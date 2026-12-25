# SSE2: integer less-than with `_mm_cmplt_epi8`, `_mm_cmplt_epi16` and `_mm_cmplt_epi32`

SSE2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `cmplt_epi8`

```rust
/// Compares packed 8-bit integers in `a` and `b` for less-than.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmplt_epi8)
#[target_feature(enable = "sse2")]
pub fn _mm_cmplt_epi8(a: __m128i, b: __m128i) -> __m128i;
```

## `cmplt_epi16`

```rust
/// Compares packed 16-bit integers in `a` and `b` for less-than.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmplt_epi16)
#[target_feature(enable = "sse2")]
pub fn _mm_cmplt_epi16(a: __m128i, b: __m128i) -> __m128i;
```

## `cmplt_epi32`

```rust
/// Compares packed 32-bit integers in `a` and `b` for less-than.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmplt_epi32)
#[target_feature(enable = "sse2")]
pub fn _mm_cmplt_epi32(a: __m128i, b: __m128i) -> __m128i;
```

Source: [`sse2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse2.rs#L991).
