# SSE2: one 16-bit lane with `_mm_extract_epi16` and `_mm_insert_epi16`

SSE2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `extract_epi16`

```rust
/// Returns the `imm8` element of `a`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_extract_epi16)
#[target_feature(enable = "sse2")]
pub fn _mm_extract_epi16(a: __m128i, const IMM8: i32) -> i32;
```

## `insert_epi16`

```rust
/// Returns a new vector where the `imm8` element of `a` is replaced with `i`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_insert_epi16)
#[target_feature(enable = "sse2")]
pub fn _mm_insert_epi16(a: __m128i, i: i32, const IMM8: i32) -> __m128i;
```

Source: [`sse2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse2.rs#L1539).
