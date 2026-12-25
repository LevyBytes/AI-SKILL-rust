# AVX2: one 128-bit half with `_mm256_extracti128_si256` and `_mm256_inserti128_si256`

AVX2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `extracti128_si256`

```rust
/// Extracts 128 bits (of integer data) from `a` selected with `IMM1`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_extracti128_si256)
#[target_feature(enable = "avx2")]
pub fn _mm256_extracti128_si256(a: __m256i, const IMM1: i32) -> __m128i;
```

## `inserti128_si256`

```rust
/// Copies `a` to `dst`, then insert 128 bits (of integer data) from `b` at the
/// location specified by `IMM1`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_inserti128_si256)
#[target_feature(enable = "avx2")]
pub fn _mm256_inserti128_si256(a: __m256i, b: __m128i, const IMM1: i32) -> __m256i;
```

Source: [`avx2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx2.rs#L931).
