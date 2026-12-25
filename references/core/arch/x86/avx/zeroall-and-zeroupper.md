# AVX: clearing YMM registers with `_mm256_zeroall` and `_mm256_zeroupper`

AVX intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `zeroall`

```rust
/// Zeroes the contents of all XMM or YMM registers.
///
/// This operation is purely a performance hint for the CPU and has no effect on the Abstract
/// Machine state.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_zeroall)
// Stable since 1.27.0
#[target_feature(enable = "avx")]
pub fn _mm256_zeroall();
```

## `zeroupper`

```rust
/// Zeroes the upper 128 bits of all YMM registers;
/// the lower 128-bits of the registers are unmodified.
///
/// This operation is purely a performance hint for the CPU and has no effect on the Abstract
/// Machine state.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_zeroupper)
// Stable since 1.27.0
#[target_feature(enable = "avx")]
pub fn _mm256_zeroupper();
```

Source: [`avx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx.rs#L1108).
