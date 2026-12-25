# SSE2: logical right shift by a register count with `_mm_srl_epi16`, `_mm_srl_epi32` and `_mm_srl_epi64`

SSE2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `srl_epi16`

```rust
/// Shifts packed 16-bit integers in `a` right by `count` while shifting in
/// zeros.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_srl_epi16)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_srl_epi16(a: __m128i, count: __m128i) -> __m128i;
```

## `srl_epi32`

```rust
/// Shifts packed 32-bit integers in `a` right by `count` while shifting in
/// zeros.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_srl_epi32)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_srl_epi32(a: __m128i, count: __m128i) -> __m128i;
```

## `srl_epi64`

```rust
/// Shifts packed 64-bit integers in `a` right by `count` while shifting in
/// zeros.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_srl_epi64)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_srl_epi64(a: __m128i, count: __m128i) -> __m128i;
```

Source: [`sse2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse2.rs#L789).
