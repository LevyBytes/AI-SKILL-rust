# SSE2: shifting the whole register by bytes with `_mm_slli_si128`, `_mm_bslli_si128`, `_mm_srli_si128` and `_mm_bsrli_si128`

SSE2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `slli_si128`

```rust
/// Shifts `a` left by `IMM8` bytes while shifting in zeros.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_slli_si128)
#[target_feature(enable = "sse2")]
pub fn _mm_slli_si128(a: __m128i, const IMM8: i32) -> __m128i;
```

## `bslli_si128`

```rust
/// Shifts `a` left by `IMM8` bytes while shifting in zeros.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_bslli_si128)
#[target_feature(enable = "sse2")]
pub fn _mm_bslli_si128(a: __m128i, const IMM8: i32) -> __m128i;
```

## `srli_si128`

```rust
/// Shifts `a` right by `IMM8` bytes while shifting in zeros.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_srli_si128)
#[target_feature(enable = "sse2")]
pub fn _mm_srli_si128(a: __m128i, const IMM8: i32) -> __m128i;
```

## `bsrli_si128`

```rust
/// Shifts `a` right by `IMM8` bytes while shifting in zeros.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_bsrli_si128)
#[target_feature(enable = "sse2")]
pub fn _mm_bsrli_si128(a: __m128i, const IMM8: i32) -> __m128i;
```

Source: [`sse2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse2.rs#L487).
