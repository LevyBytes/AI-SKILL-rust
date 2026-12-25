# AVX-512BW: `_kshiftli` and `_kshiftri` for `mask32` and `mask64`, mask shifts

AVX-512BW intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `kshiftli_mask32`

```rust
/// Shift the bits of 32-bit mask a left by count while shifting in zeros, and store the least significant 32 bits of the result in k.
///
/// [Intel's Documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_kshiftli_mask32)
#[target_feature(enable = "avx512bw")]
pub fn _kshiftli_mask32(a: __mmask32, const COUNT: u32) -> __mmask32;
```

## `kshiftli_mask64`

```rust
/// Shift the bits of 64-bit mask a left by count while shifting in zeros, and store the least significant 32 bits of the result in k.
///
/// [Intel's Documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_kshiftli_mask64)
#[target_feature(enable = "avx512bw")]
pub fn _kshiftli_mask64(a: __mmask64, const COUNT: u32) -> __mmask64;
```

## `kshiftri_mask32`

```rust
/// Shift the bits of 32-bit mask a right by count while shifting in zeros, and store the least significant 32 bits of the result in k.
///
/// [Intel's Documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_kshiftri_mask32)
#[target_feature(enable = "avx512bw")]
pub fn _kshiftri_mask32(a: __mmask32, const COUNT: u32) -> __mmask32;
```

## `kshiftri_mask64`

```rust
/// Shift the bits of 64-bit mask a right by count while shifting in zeros, and store the least significant 32 bits of the result in k.
///
/// [Intel's Documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_kshiftri_mask64)
#[target_feature(enable = "avx512bw")]
pub fn _kshiftri_mask64(a: __mmask64, const COUNT: u32) -> __mmask64;
```

Source: [`avx512bw.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512bw.rs#L11198).
