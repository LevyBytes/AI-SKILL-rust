# SSE2: bitwise `_mm_and_pd`, `_mm_andnot_pd`, `_mm_or_pd` and `_mm_xor_pd`

SSE2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `and_pd`

```rust
/// Computes the bitwise AND of packed double-precision (64-bit) floating-point
/// elements in `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_and_pd)
#[target_feature(enable = "sse2")]
pub fn _mm_and_pd(a: __m128d, b: __m128d) -> __m128d;
```

## `andnot_pd`

```rust
/// Computes the bitwise NOT of `a` and then AND with `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_andnot_pd)
#[target_feature(enable = "sse2")]
pub fn _mm_andnot_pd(a: __m128d, b: __m128d) -> __m128d;
```

## `or_pd`

```rust
/// Computes the bitwise OR of `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_or_pd)
#[target_feature(enable = "sse2")]
pub fn _mm_or_pd(a: __m128d, b: __m128d) -> __m128d;
```

## `xor_pd`

```rust
/// Computes the bitwise XOR of `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_xor_pd)
#[target_feature(enable = "sse2")]
pub fn _mm_xor_pd(a: __m128d, b: __m128d) -> __m128d;
```

Source: [`sse2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse2.rs#L1969).
