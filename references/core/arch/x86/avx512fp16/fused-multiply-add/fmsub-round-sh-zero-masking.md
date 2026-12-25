# AVX-512 FP16: `_mm_maskz_fmsub_round_sh`

AVX-512 FP16 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.94.0 unless an entry says otherwise.

## `fmsub_round_sh`

```rust
/// Multiply the lower half-precision (16-bit) floating-point elements in a and b, and subtract packed elements
/// in c from the intermediate result. Store the result in the lower element of dst using zeromask k (the element
/// is zeroed out when mask bit 0 is not set), and copy the upper 7 packed elements from a to the
/// upper elements of dst.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_maskz_fmsub_round_sh)
#[target_feature(enable = "avx512fp16")]
pub fn _mm_maskz_fmsub_round_sh(
    k: __mmask8,
    a: __m128h,
    b: __m128h,
    c: __m128h,
    const ROUNDING: i32,
) -> __m128h;
```

Source: [`avx512fp16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512fp16.rs#L6244).
