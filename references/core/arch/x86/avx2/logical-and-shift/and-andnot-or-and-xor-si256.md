# AVX2: bitwise `_mm256_and_si256`, `_mm256_andnot_si256`, `_mm256_or_si256` and `_mm256_xor_si256`

AVX2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `and_si256`

```rust
/// Computes the bitwise AND of 256 bits (representing integer data)
/// in `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_and_si256)
#[target_feature(enable = "avx2")]
pub fn _mm256_and_si256(a: __m256i, b: __m256i) -> __m256i;
```

## `andnot_si256`

```rust
/// Computes the bitwise NOT of 256 bits (representing integer data)
/// in `a` and then AND with `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_andnot_si256)
#[target_feature(enable = "avx2")]
pub fn _mm256_andnot_si256(a: __m256i, b: __m256i) -> __m256i;
```

## `or_si256`

```rust
/// Computes the bitwise OR of 256 bits (representing integer data) in `a`
/// and `b`
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_or_si256)
#[target_feature(enable = "avx2")]
pub fn _mm256_or_si256(a: __m256i, b: __m256i) -> __m256i;
```

## `xor_si256`

```rust
/// Computes the bitwise XOR of 256 bits (representing integer data)
/// in `a` and `b`
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_xor_si256)
#[target_feature(enable = "avx2")]
pub fn _mm256_xor_si256(a: __m256i, b: __m256i) -> __m256i;
```

Source: [`avx2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx2.rs#L263).
