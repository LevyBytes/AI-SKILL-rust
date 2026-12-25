# SSE2: sign bits as an integer mask with `_mm_movemask_epi8` and `_mm_movemask_pd`

SSE2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `movemask_epi8`

```rust
/// Returns a mask of the most significant bit of each element in `a`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_movemask_epi8)
#[target_feature(enable = "sse2")]
pub fn _mm_movemask_epi8(a: __m128i) -> i32;
```

## `movemask_pd`

```rust
/// Returns a mask of the most significant bit of each element in `a`.
///
/// The mask is stored in the 2 least significant bits of the return value.
/// All other bits are set to `0`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_movemask_pd)
#[target_feature(enable = "sse2")]
pub fn _mm_movemask_pd(a: __m128d) -> i32;
```

Source: [`sse2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse2.rs#L1566).
