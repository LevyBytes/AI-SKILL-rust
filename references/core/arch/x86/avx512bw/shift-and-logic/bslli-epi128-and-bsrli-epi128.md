# AVX-512BW: `bslli_epi128` and `bsrli_epi128`, byte shifts of 128-bit lanes

AVX-512BW intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `bslli_epi128`

```rust
/// Shift 128-bit lanes in a left by imm8 bytes while shifting in zeros, and store the results in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_bslli_epi128&expand=591)
#[target_feature(enable = "avx512bw")]
pub fn _mm512_bslli_epi128(a: __m512i, const IMM8: i32) -> __m512i;
```

## `bsrli_epi128`

```rust
/// Shift 128-bit lanes in a right by imm8 bytes while shifting in zeros, and store the results in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_bsrli_epi128&expand=594)
#[target_feature(enable = "avx512bw")]
pub fn _mm512_bsrli_epi128(a: __m512i, const IMM8: i32) -> __m512i;
```

Source: [`avx512bw.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512bw.rs#L11933).
