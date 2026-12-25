# SSE4.2: string compares that return a mask vector, `_mm_cmpistrm` and `_mm_cmpestrm`

SSE4.2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0 unless an entry says otherwise.

## `cmpistrm`

```rust
/// Compares packed strings with implicit lengths in `a` and `b` using the
/// control in `IMM8`, and return the generated mask.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmpistrm)
#[target_feature(enable = "sse4.2")]
pub fn _mm_cmpistrm(a: __m128i, b: __m128i, const IMM8: i32) -> __m128i;
```

## `cmpestrm`

```rust
/// Compares packed strings in `a` and `b` with lengths `la` and `lb`
/// using the control in `IMM8`, and return the generated mask.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmpestrm)
#[target_feature(enable = "sse4.2")]
pub fn _mm_cmpestrm(a: __m128i, la: i32, b: __m128i, lb: i32, const IMM8: i32) -> __m128i;
```

Source: [`sse42.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse42.rs#L76).
