# AVX2: repeating 128 bits of integers with `_mm256_broadcastsi128_si256` and `_mm_broadcastsi128_si256`

AVX2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `broadcastsi128_si256`

```rust
/// Broadcasts 128 bits of integer data from a to all 128-bit lanes in
/// the 256-bit returned value.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_broadcastsi128_si256)
// Stable since 1.82.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx2")]
pub fn _mm_broadcastsi128_si256(a: __m128i) -> __m256i;

/// Broadcasts 128 bits of integer data from a to all 128-bit lanes in
/// the 256-bit returned value.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_broadcastsi128_si256)
#[target_feature(enable = "avx2")]
pub fn _mm256_broadcastsi128_si256(a: __m128i) -> __m256i;
```

Source: [`avx2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx2.rs#L572).
