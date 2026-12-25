# SSE2: moving the lowest element with `_mm_cvtsi32_si128`, `_mm_cvtsi128_si32` and `_mm_cvtsd_f64`

SSE2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `cvtsi32_si128`

```rust
/// Returns a vector whose lowest element is `a` and all higher elements are
/// `0`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvtsi32_si128)
#[target_feature(enable = "sse2")]
pub fn _mm_cvtsi32_si128(a: i32) -> __m128i;
```

## `cvtsi128_si32`

```rust
/// Returns the lowest element of `a`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvtsi128_si32)
#[target_feature(enable = "sse2")]
pub fn _mm_cvtsi128_si32(a: __m128i) -> i32;
```

## `cvtsd_f64`

```rust
/// Returns the lower double-precision (64-bit) floating-point element of `a`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvtsd_f64)
#[target_feature(enable = "sse2")]
pub fn _mm_cvtsd_f64(a: __m128d) -> f64;
```

Source: [`sse2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse2.rs#L1081).
