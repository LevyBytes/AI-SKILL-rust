# SSE2: building a `__m128d` with `_mm_set_pd`, `_mm_setr_pd` and `_mm_set_sd`

SSE2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `set_pd`

```rust
/// Sets packed double-precision (64-bit) floating-point elements in the return
/// value with the supplied values.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_set_pd)
#[target_feature(enable = "sse2")]
pub fn _mm_set_pd(a: f64, b: f64) -> __m128d;
```

## `setr_pd`

```rust
/// Sets packed double-precision (64-bit) floating-point elements in the return
/// value with the supplied values in reverse order.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_setr_pd)
#[target_feature(enable = "sse2")]
pub fn _mm_setr_pd(a: f64, b: f64) -> __m128d;
```

## `set_sd`

```rust
/// Copies double-precision (64-bit) floating-point element `a` to the lower
/// element of the packed 64-bit return value.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_set_sd)
#[target_feature(enable = "sse2")]
pub fn _mm_set_sd(a: f64) -> __m128d;
```

Source: [`sse2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse2.rs#L2618).
