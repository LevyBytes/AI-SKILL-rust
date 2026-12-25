# AVX-512 FP16: `comi_sh` and `comi_round_sh`, scalar comparison into an integer

AVX-512 FP16 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.94.0 unless an entry says otherwise.

## `comi_sh`

```rust
/// Compare the lower half-precision (16-bit) floating-point elements in a and b based on the comparison
/// operand specified by imm8, and return the boolean result (0 or 1).
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_comi_sh)
#[target_feature(enable = "avx512fp16")]
pub fn _mm_comi_sh(a: __m128h, b: __m128h, const IMM5: i32) -> i32;
```

## `comi_round_sh`

```rust
/// Compare the lower half-precision (16-bit) floating-point elements in a and b based on the comparison
/// operand specified by imm8, and return the boolean result (0 or 1).
/// Exceptions can be suppressed by passing _MM_FROUND_NO_EXC in the sae parameter.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_comi_round_sh)
#[target_feature(enable = "avx512fp16")]
pub fn _mm_comi_round_sh(a: __m128h, b: __m128h, const IMM5: i32, const SAE: i32) -> i32;
```

Source: [`avx512fp16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512fp16.rs#L914).
