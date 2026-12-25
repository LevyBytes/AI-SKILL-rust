# AVX-512F: bitwise logic on whole 512-bit registers with `and_si512`, `or_si512`, `xor_si512` and `andnot_si512`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `and_si512`

```rust
/// Compute the bitwise AND of 512 bits (representing integer data) in a and b, and store the result in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_and_si512&expand=302)
#[target_feature(enable = "avx512f")]
pub fn _mm512_and_si512(a: __m512i, b: __m512i) -> __m512i;
```

## `or_si512`

```rust
/// Compute the bitwise OR of 512 bits (representing integer data) in a and b, and store the result in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_or_si512&expand=4072)
#[target_feature(enable = "avx512f")]
pub fn _mm512_or_si512(a: __m512i, b: __m512i) -> __m512i;
```

## `xor_si512`

```rust
/// Compute the bitwise XOR of 512 bits (representing integer data) in a and b, and store the result in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_xor_si512&expand=6172)
#[target_feature(enable = "avx512f")]
pub fn _mm512_xor_si512(a: __m512i, b: __m512i) -> __m512i;
```

## `andnot_si512`

```rust
/// Compute the bitwise NOT of 512 bits (representing integer data) in a and then AND with b, and store the result in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_andnot_si512&expand=340)
#[target_feature(enable = "avx512f")]
pub fn _mm512_andnot_si512(a: __m512i, b: __m512i) -> __m512i;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L29523).
