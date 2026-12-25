# SSE2: averages of unsigned integers with `_mm_avg_epu8` and `_mm_avg_epu16`

SSE2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `avg_epu8`

```rust
/// Averages packed unsigned 8-bit integers in `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_avg_epu8)
#[target_feature(enable = "sse2")]
pub fn _mm_avg_epu8(a: __m128i, b: __m128i) -> __m128i;
```

## `avg_epu16`

```rust
/// Averages packed unsigned 16-bit integers in `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_avg_epu16)
#[target_feature(enable = "sse2")]
pub fn _mm_avg_epu16(a: __m128i, b: __m128i) -> __m128i;
```

Source: [`sse2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse2.rs#L182).
