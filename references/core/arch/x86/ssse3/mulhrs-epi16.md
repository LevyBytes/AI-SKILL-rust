# SSSE3: rounded high multiplication with `_mm_mulhrs_epi16`

SSSE3 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `mulhrs_epi16`

```rust
/// Multiplies packed 16-bit signed integer values, truncate the 32-bit
/// product to the 18 most significant bits by right-shifting, round the
/// truncated value by adding 1, and write bits `[16:1]` to the destination.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_mulhrs_epi16)
// Stable since 1.27.0
#[target_feature(enable = "ssse3")]
pub fn _mm_mulhrs_epi16(a: __m128i, b: __m128i) -> __m128i;
```

Source: [`ssse3.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/ssse3.rs#L301).
