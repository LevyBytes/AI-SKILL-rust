# AVX-512F: comparing the lowest floats to a 0 or 1 result with `comi_round_ss` and `comi_round_sd`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `comi_round_ss`

```rust
/// Compare the lower single-precision (32-bit) floating-point element in a and b based on the comparison operand specified by imm8, and return the boolean result (0 or 1).\
/// Exceptions can be suppressed by passing _MM_FROUND_NO_EXC in the sae parameter.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_comi_round_ss&expand=1175)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub fn _mm_comi_round_ss(a: __m128, b: __m128, const IMM5: i32, const SAE: i32) -> i32;
```

## `comi_round_sd`

```rust
/// Compare the lower double-precision (64-bit) floating-point element in a and b based on the comparison operand specified by imm8, and return the boolean result (0 or 1).\
/// Exceptions can be suppressed by passing _MM_FROUND_NO_EXC in the sae parameter.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_comi_round_sd&expand=1174)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub fn _mm_comi_round_sd(a: __m128d, b: __m128d, const IMM5: i32, const SAE: i32) -> i32;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L43599).
