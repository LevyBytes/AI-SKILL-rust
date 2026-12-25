# SSSE3: concatenate and shift by bytes with `_mm_alignr_epi8`

SSSE3 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `alignr_epi8`

```rust
/// Concatenate 16-byte blocks in `a` and `b` into a 32-byte temporary result,
/// shift the result right by `n` bytes, and returns the low 16 bytes.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_alignr_epi8)
#[target_feature(enable = "ssse3")]
pub fn _mm_alignr_epi8(a: __m128i, b: __m128i, const IMM8: i32) -> __m128i;
```

Source: [`ssse3.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/ssse3.rs#L111).
