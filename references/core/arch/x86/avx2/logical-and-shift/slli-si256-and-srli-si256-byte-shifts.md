# AVX2: shifting 128-bit halves by bytes with `_mm256_slli_si256`, `_mm256_bslli_epi128`, `_mm256_srli_si256` and `_mm256_bsrli_epi128`

AVX2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `slli_si256`

```rust
/// Shifts 128-bit lanes in `a` left by `imm8` bytes while shifting in zeros.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_slli_si256)
#[target_feature(enable = "avx2")]
pub fn _mm256_slli_si256(a: __m256i, const IMM8: i32) -> __m256i;
```

## `bslli_epi128`

```rust
/// Shifts 128-bit lanes in `a` left by `imm8` bytes while shifting in zeros.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_bslli_epi128)
#[target_feature(enable = "avx2")]
pub fn _mm256_bslli_epi128(a: __m256i, const IMM8: i32) -> __m256i;
```

## `srli_si256`

```rust
/// Shifts 128-bit lanes in `a` right by `imm8` bytes while shifting in zeros.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_srli_si256)
#[target_feature(enable = "avx2")]
pub fn _mm256_srli_si256(a: __m256i, const IMM8: i32) -> __m256i;
```

## `bsrli_epi128`

```rust
/// Shifts 128-bit lanes in `a` right by `imm8` bytes while shifting in zeros.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_bsrli_epi128)
#[target_feature(enable = "avx2")]
pub fn _mm256_bsrli_epi128(a: __m256i, const IMM8: i32) -> __m256i;
```

Source: [`avx2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx2.rs#L2797).
