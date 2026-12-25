# AVX-512F: shifting a mask with `_kshiftli_mask16` and `_kshiftri_mask16`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `kshiftli_mask16`

```rust
/// Shift 16-bit mask a left by count bits while shifting in zeros, and store the result in dst.
///
/// [Intel's Documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_kshiftli_mask16)
#[target_feature(enable = "avx512f")]
pub fn _kshiftli_mask16(a: __mmask16, const COUNT: u32) -> __mmask16;
```

## `kshiftri_mask16`

```rust
/// Shift 16-bit mask a right by count bits while shifting in zeros, and store the result in dst.
///
/// [Intel's Documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_kshiftri_mask16)
#[target_feature(enable = "avx512f")]
pub fn _kshiftri_mask16(a: __mmask16, const COUNT: u32) -> __mmask16;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L30509).
