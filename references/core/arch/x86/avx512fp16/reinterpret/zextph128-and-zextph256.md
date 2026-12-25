# AVX-512 FP16: `zextph128_ph256`, `zextph256_ph512` and `zextph128_ph512`, widening with zeros

AVX-512 FP16 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.94.0 unless an entry says otherwise.

## `zextph128_ph256`

```rust
/// Cast vector of type `__m256h` to type `__m128h`. The upper 8 elements of the result are zeroed.
/// This intrinsic can generate the `vzeroupper` instruction, but most of the time it does not generate
/// any instructions.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm256_zextph128_ph256)
// Stable since 1.94.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512fp16")]
pub fn _mm256_zextph128_ph256(a: __m128h) -> __m256h;
```

## `zextph256_ph512`

```rust
/// Cast vector of type `__m256h` to type `__m512h`. The upper 16 elements of the result are zeroed.
/// This intrinsic can generate the `vzeroupper` instruction, but most of the time it does not generate
/// any instructions.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm512_zextph256_ph512)
// Stable since 1.94.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512fp16")]
pub fn _mm512_zextph256_ph512(a: __m256h) -> __m512h;
```

## `zextph128_ph512`

```rust
/// Cast vector of type `__m128h` to type `__m512h`. The upper 24 elements of the result are zeroed.
/// This intrinsic can generate the `vzeroupper` instruction, but most of the time it does not generate
/// any instructions.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm512_zextph128_ph512)
// Stable since 1.94.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512fp16")]
pub fn _mm512_zextph128_ph512(a: __m128h) -> __m512h;
```

Source: [`avx512fp16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512fp16.rs#L644).
