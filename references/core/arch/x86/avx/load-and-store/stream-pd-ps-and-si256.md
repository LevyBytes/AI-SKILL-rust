# AVX: non-temporal stores `_mm256_stream_pd`, `_mm256_stream_ps` and `_mm256_stream_si256`

AVX intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `stream_pd`

```rust
/// Moves double-precision values from a 256-bit vector of `[4 x double]`
/// to a 32-byte aligned memory location. To minimize caching, the data is
/// flagged as non-temporal (unlikely to be used again soon).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_stream_pd)
///
/// # Safety of non-temporal stores
///
/// After using this intrinsic, but before any other access to the memory that this intrinsic
/// mutates, a call to [`_mm_sfence`] must be performed by the thread that used the intrinsic. In
/// particular, functions that call this intrinsic should generally call `_mm_sfence` before they
/// return.
///
/// See [`_mm_sfence`] for details.
// Stable since 1.27.0
#[target_feature(enable = "avx")]
pub unsafe fn _mm256_stream_pd(mem_addr: *mut f64, a: __m256d);
```

## `stream_ps`

```rust
/// Moves single-precision floating point values from a 256-bit vector
/// of `[8 x float]` to a 32-byte aligned memory location. To minimize
/// caching, the data is flagged as non-temporal (unlikely to be used again
/// soon).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_stream_ps)
///
/// # Safety of non-temporal stores
///
/// After using this intrinsic, but before any other access to the memory that this intrinsic
/// mutates, a call to [`_mm_sfence`] must be performed by the thread that used the intrinsic. In
/// particular, functions that call this intrinsic should generally call `_mm_sfence` before they
/// return.
///
/// See [`_mm_sfence`] for details.
// Stable since 1.27.0
#[target_feature(enable = "avx")]
pub unsafe fn _mm256_stream_ps(mem_addr: *mut f32, a: __m256);
```

## `stream_si256`

```rust
/// Moves integer data from a 256-bit integer vector to a 32-byte
/// aligned memory location. To minimize caching, the data is flagged as
/// non-temporal (unlikely to be used again soon)
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_stream_si256)
///
/// # Safety of non-temporal stores
///
/// After using this intrinsic, but before any other access to the memory that this intrinsic
/// mutates, a call to [`_mm_sfence`] must be performed by the thread that used the intrinsic. In
/// particular, functions that call this intrinsic should generally call `_mm_sfence` before they
/// return.
///
/// See [`_mm_sfence`] for details.
// Stable since 1.27.0
#[target_feature(enable = "avx")]
pub unsafe fn _mm256_stream_si256(mem_addr: *mut __m256i, a: __m256i);
```

Source: [`avx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx.rs#L1961).
