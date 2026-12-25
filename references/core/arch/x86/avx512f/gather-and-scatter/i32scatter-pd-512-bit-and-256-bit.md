# AVX-512F: scattering packed double-precision floats from 512-bit and 256-bit vectors by 32-bit index with `i32scatter_pd`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `i32scatter_pd`

```rust
/// Scatter double-precision (64-bit) floating-point elements from a into memory using 32-bit indices. 64-bit elements are stored at addresses starting at base_addr and offset by each 32-bit element in vindex (each index is scaled by the factor in scale). scale should be 1, 2, 4 or 8.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_i32scatter_pd&expand=3044)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub unsafe fn _mm512_i32scatter_pd(
    slice: *mut f64,
    offsets: __m256i,
    src: __m512d,
    const SCALE: i32,
);

/// Scatter double-precision (64-bit) floating-point elements from a into memory using 32-bit indices. 64-bit elements are stored at addresses starting at base_addr and offset by each 32-bit element in vindex (each index is scaled by the factor in scale) subject to mask k (elements are not stored when the corresponding mask bit is not set). scale should be 1, 2, 4 or 8.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_i32scatter_pd&expand=3045)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub unsafe fn _mm512_mask_i32scatter_pd(
    slice: *mut f64,
    mask: __mmask8,
    offsets: __m256i,
    src: __m512d,
    const SCALE: i32,
);

/// Stores 4 double-precision (64-bit) floating-point elements from a to memory starting at location base_addr
/// at packed 32-bit integer indices stored in vindex scaled by scale
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm256_i32scatter_pd)
// Stable since 1.89.0
#[target_feature(enable = "avx512f,avx512vl")]
pub unsafe fn _mm256_i32scatter_pd(
    base_addr: *mut f64,
    vindex: __m128i,
    a: __m256d,
    const SCALE: i32,
);
```

```rust
/// Stores 4 double-precision (64-bit) floating-point elements from a to memory starting at location base_addr
/// at packed 32-bit integer indices stored in vindex scaled by scale using writemask k (elements whose corresponding
/// mask bit is not set are not written to memory).
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm256_mask_i32scatter_pd)
// Stable since 1.89.0
#[target_feature(enable = "avx512f,avx512vl")]
pub unsafe fn _mm256_mask_i32scatter_pd(
    base_addr: *mut f64,
    k: __mmask8,
    vindex: __m128i,
    a: __m256d,
    const SCALE: i32,
);
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L17445).
