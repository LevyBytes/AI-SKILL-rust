# AVX2: any order of four 64-bit lanes with `_mm256_permute4x64_epi64` and `_mm256_permute4x64_pd`

AVX2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `permute4x64_epi64`

```rust
/// Permutes 64-bit integers from `a` using control mask `imm8`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_permute4x64_epi64)
#[target_feature(enable = "avx2")]
pub fn _mm256_permute4x64_epi64(a: __m256i, const IMM8: i32) -> __m256i;
```

## `permute4x64_pd`

```rust
/// Shuffles 64-bit floating-point elements in `a` across lanes using the
/// control in `imm8`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_permute4x64_pd)
#[target_feature(enable = "avx2")]
pub fn _mm256_permute4x64_pd(a: __m256d, const IMM8: i32) -> __m256d;
```

Source: [`avx2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx2.rs#L2389).
