# SSE3: alternating add and subtract with `_mm_addsub_ps` and `_mm_addsub_pd`

SSE3 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `addsub_ps`

```rust
/// Alternatively add and subtract packed single-precision (32-bit)
/// floating-point elements in `a` to/from packed elements in `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_addsub_ps)
#[target_feature(enable = "sse3")]
pub fn _mm_addsub_ps(a: __m128, b: __m128) -> __m128;
```

## `addsub_pd`

```rust
/// Alternatively add and subtract packed double-precision (64-bit)
/// floating-point elements in `a` to/from packed elements in `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_addsub_pd)
#[target_feature(enable = "sse3")]
pub fn _mm_addsub_pd(a: __m128d, b: __m128d) -> __m128d;
```

Source: [`sse3.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse3.rs#L18).
