# SSE: loading one float into every lane with `_mm_load1_ps` and `_mm_load_ps1`

SSE intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0 unless an entry says otherwise.

## `load1_ps`

```rust
/// Construct a `__m128` by duplicating the value read from `p` into all
/// elements.
///
/// This corresponds to instructions `VMOVSS` / `MOVSS` followed by some
/// shuffling.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_load1_ps)
// Stable since 1.27.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "sse")]
pub unsafe fn _mm_load1_ps(p: *const f32) -> __m128;
```

## `load_ps1`

```rust
/// Alias for [`_mm_load1_ps`](fn._mm_load1_ps.html)
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_load_ps1)
// Stable since 1.27.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "sse")]
pub unsafe fn _mm_load_ps1(p: *const f32) -> __m128;
```

Source: [`sse.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse.rs#L1161).
