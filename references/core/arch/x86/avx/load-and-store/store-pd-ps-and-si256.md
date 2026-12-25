# AVX: aligned stores `_mm256_store_pd`, `_mm256_store_ps` and `_mm256_store_si256`

AVX intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `store_pd`

```rust
/// Stores 256-bits (composed of 4 packed double-precision (64-bit)
/// floating-point elements) from `a` into memory.
/// `mem_addr` must be aligned on a 32-byte boundary or a
/// general-protection exception may be generated.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_store_pd)
#[target_feature(enable = "avx")]
pub unsafe fn _mm256_store_pd(mem_addr: *mut f64, a: __m256d);
```

## `store_ps`

```rust
/// Stores 256-bits (composed of 8 packed single-precision (32-bit)
/// floating-point elements) from `a` into memory.
/// `mem_addr` must be aligned on a 32-byte boundary or a
/// general-protection exception may be generated.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_store_ps)
#[target_feature(enable = "avx")]
pub unsafe fn _mm256_store_ps(mem_addr: *mut f32, a: __m256);
```

## `store_si256`

```rust
/// Stores 256-bits of integer data from `a` into memory.
/// `mem_addr` must be aligned on a 32-byte boundary or a
/// general-protection exception may be generated.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_store_si256)
#[target_feature(enable = "avx")]
pub unsafe fn _mm256_store_si256(mem_addr: *mut __m256i, a: __m256i);
```

Source: [`avx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx.rs#L1570).
