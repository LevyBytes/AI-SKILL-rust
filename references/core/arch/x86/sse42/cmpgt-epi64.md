# SSE4.2: 64-bit integer greater-than with `_mm_cmpgt_epi64`

SSE4.2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0 unless an entry says otherwise.

## `cmpgt_epi64`

```rust
/// Compares packed 64-bit integers in `a` and `b` for greater-than,
/// return the results.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmpgt_epi64)
// Stable since 1.27.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "sse4.2")]
pub fn _mm_cmpgt_epi64(a: __m128i, b: __m128i) -> __m128i;
```

Source: [`sse42.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse42.rs#L567).
