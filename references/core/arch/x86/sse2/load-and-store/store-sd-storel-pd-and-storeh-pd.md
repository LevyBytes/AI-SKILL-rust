# SSE2: storing one double from the low or high lane with `_mm_store_sd`, `_mm_storel_pd` and `_mm_storeh_pd`

SSE2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `store_sd`

```rust
/// Stores the lower 64 bits of a 128-bit vector of `[2 x double]` to a
/// memory location.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_store_sd)
#[target_feature(enable = "sse2")]
pub unsafe fn _mm_store_sd(mem_addr: *mut f64, a: __m128d);
```

## `storel_pd`

```rust
/// Stores the lower 64 bits of a 128-bit vector of `[2 x double]` to a
/// memory location.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_storel_pd)
#[target_feature(enable = "sse2")]
pub unsafe fn _mm_storel_pd(mem_addr: *mut f64, a: __m128d);
```

## `storeh_pd`

```rust
/// Stores the upper 64 bits of a 128-bit vector of `[2 x double]` to a
/// memory location.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_storeh_pd)
#[target_feature(enable = "sse2")]
pub unsafe fn _mm_storeh_pd(mem_addr: *mut f64, a: __m128d);
```

Source: [`sse2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse2.rs#L2766).
