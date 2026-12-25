# SSE3: duplicating lanes with `_mm_movedup_pd`, `_mm_loaddup_pd`, `_mm_movehdup_ps` and `_mm_moveldup_ps`

SSE3 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `movedup_pd`

```rust
/// Duplicate the low double-precision (64-bit) floating-point element
/// from `a`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_movedup_pd)
#[target_feature(enable = "sse3")]
pub fn _mm_movedup_pd(a: __m128d) -> __m128d;
```

## `loaddup_pd`

```rust
/// Loads a double-precision (64-bit) floating-point element from memory
/// into both elements of return vector.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_loaddup_pd)
#[target_feature(enable = "sse3")]
pub unsafe fn _mm_loaddup_pd(mem_addr: *const f64) -> __m128d;
```

## `movehdup_ps`

```rust
/// Duplicate odd-indexed single-precision (32-bit) floating-point elements
/// from `a`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_movehdup_ps)
#[target_feature(enable = "sse3")]
pub fn _mm_movehdup_ps(a: __m128) -> __m128;
```

## `moveldup_ps`

```rust
/// Duplicate even-indexed single-precision (32-bit) floating-point elements
/// from `a`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_moveldup_ps)
#[target_feature(enable = "sse3")]
pub fn _mm_moveldup_ps(a: __m128) -> __m128;
```

Source: [`sse3.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse3.rs#L137).
