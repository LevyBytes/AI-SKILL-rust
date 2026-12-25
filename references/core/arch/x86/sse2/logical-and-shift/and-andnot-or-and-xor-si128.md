# SSE2: bitwise `_mm_and_si128`, `_mm_andnot_si128`, `_mm_or_si128` and `_mm_xor_si128`

SSE2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `and_si128`

```rust
/// Computes the bitwise AND of 128 bits (representing integer data) in `a` and
/// `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_and_si128)
#[target_feature(enable = "sse2")]
pub fn _mm_and_si128(a: __m128i, b: __m128i) -> __m128i;
```

## `andnot_si128`

```rust
/// Computes the bitwise NOT of 128 bits (representing integer data) in `a` and
/// then AND with `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_andnot_si128)
#[target_feature(enable = "sse2")]
pub fn _mm_andnot_si128(a: __m128i, b: __m128i) -> __m128i;
```

## `or_si128`

```rust
/// Computes the bitwise OR of 128 bits (representing integer data) in `a` and
/// `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_or_si128)
#[target_feature(enable = "sse2")]
pub fn _mm_or_si128(a: __m128i, b: __m128i) -> __m128i;
```

## `xor_si128`

```rust
/// Computes the bitwise XOR of 128 bits (representing integer data) in `a` and
/// `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_xor_si128)
#[target_feature(enable = "sse2")]
pub fn _mm_xor_si128(a: __m128i, b: __m128i) -> __m128i;
```

Source: [`sse2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse2.rs#L868).
