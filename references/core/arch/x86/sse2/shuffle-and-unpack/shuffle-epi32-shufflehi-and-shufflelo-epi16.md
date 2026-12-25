# SSE2: rearranging integer lanes with `_mm_shuffle_epi32`, `_mm_shufflehi_epi16` and `_mm_shufflelo_epi16`

SSE2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `shuffle_epi32`

```rust
/// Shuffles 32-bit integers in `a` using the control in `IMM8`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_shuffle_epi32)
#[target_feature(enable = "sse2")]
pub fn _mm_shuffle_epi32(a: __m128i, const IMM8: i32) -> __m128i;
```

## `shufflehi_epi16`

```rust
/// Shuffles 16-bit integers in the high 64 bits of `a` using the control in
/// `IMM8`.
///
/// Put the results in the high 64 bits of the returned vector, with the low 64
/// bits being copied from `a`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_shufflehi_epi16)
#[target_feature(enable = "sse2")]
pub fn _mm_shufflehi_epi16(a: __m128i, const IMM8: i32) -> __m128i;
```

## `shufflelo_epi16`

```rust
/// Shuffles 16-bit integers in the low 64 bits of `a` using the control in
/// `IMM8`.
///
/// Put the results in the low 64 bits of the returned vector, with the high 64
/// bits being copied from `a`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_shufflelo_epi16)
#[target_feature(enable = "sse2")]
pub fn _mm_shufflelo_epi16(a: __m128i, const IMM8: i32) -> __m128i;
```

Source: [`sse2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse2.rs#L1583).
