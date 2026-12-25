# AVX2: selecting 128-bit halves of two vectors with `_mm256_permute2x128_si256`

AVX2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `permute2x128_si256`

```rust
/// Shuffles 128-bits of integer data selected by `imm8` from `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_permute2x128_si256)
#[target_feature(enable = "avx2")]
pub fn _mm256_permute2x128_si256(a: __m256i, b: __m256i, const IMM8: i32) -> __m256i;
```

Source: [`avx2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx2.rs#L2416).
