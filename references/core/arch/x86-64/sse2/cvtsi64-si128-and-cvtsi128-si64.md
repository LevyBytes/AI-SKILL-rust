# SSE2: moving an `i64` with `_mm_cvtsi64_si128`, `_mm_cvtsi128_si64` and their `x` forms

SSE2 intrinsics, `std::arch::x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `cvtsi64_si128`

```rust
/// Returns a vector whose lowest element is `a` and all higher elements are
/// `0`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvtsi64_si128)
#[target_feature(enable = "sse2")]
pub fn _mm_cvtsi64_si128(a: i64) -> __m128i;
```

## `cvtsi64x_si128`

```rust
/// Returns a vector whose lowest element is `a` and all higher elements are
/// `0`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvtsi64x_si128)
#[target_feature(enable = "sse2")]
pub fn _mm_cvtsi64x_si128(a: i64) -> __m128i;
```

## `cvtsi128_si64`

```rust
/// Returns the lowest element of `a`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvtsi128_si64)
#[target_feature(enable = "sse2")]
pub fn _mm_cvtsi128_si64(a: __m128i) -> i64;
```

## `cvtsi128_si64x`

```rust
/// Returns the lowest element of `a`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvtsi128_si64x)
#[target_feature(enable = "sse2")]
pub fn _mm_cvtsi128_si64x(a: __m128i) -> i64;
```

Source: [`sse2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86_64/sse2.rs#L99).
