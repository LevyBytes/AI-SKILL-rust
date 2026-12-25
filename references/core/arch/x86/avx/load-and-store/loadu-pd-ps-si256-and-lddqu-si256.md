# AVX: unaligned loads `_mm256_loadu_pd`, `_mm256_loadu_ps`, `_mm256_loadu_si256` and `_mm256_lddqu_si256`

AVX intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `loadu_pd`

```rust
/// Loads 256-bits (composed of 4 packed double-precision (64-bit)
/// floating-point elements) from memory into result.
/// `mem_addr` does not need to be aligned on any particular boundary.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_loadu_pd)
#[target_feature(enable = "avx")]
pub unsafe fn _mm256_loadu_pd(mem_addr: *const f64) -> __m256d;
```

## `loadu_ps`

```rust
/// Loads 256-bits (composed of 8 packed single-precision (32-bit)
/// floating-point elements) from memory into result.
/// `mem_addr` does not need to be aligned on any particular boundary.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_loadu_ps)
#[target_feature(enable = "avx")]
pub unsafe fn _mm256_loadu_ps(mem_addr: *const f32) -> __m256;
```

## `loadu_si256`

```rust
/// Loads 256-bits of integer data from memory into result.
/// `mem_addr` does not need to be aligned on any particular boundary.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_loadu_si256)
#[target_feature(enable = "avx")]
pub unsafe fn _mm256_loadu_si256(mem_addr: *const __m256i) -> __m256i;
```

## `lddqu_si256`

```rust
/// Loads 256-bits of integer data from unaligned memory into result.
/// This intrinsic may perform better than `_mm256_loadu_si256` when the
/// data crosses a cache line boundary.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_lddqu_si256)
// Stable since 1.27.0
#[target_feature(enable = "avx")]
pub unsafe fn _mm256_lddqu_si256(mem_addr: *const __m256i) -> __m256i;
```

Source: [`avx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx.rs#L1622).
