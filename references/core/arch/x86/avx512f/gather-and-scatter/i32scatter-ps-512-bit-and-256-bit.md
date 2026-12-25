# AVX-512F: scattering packed single-precision floats from 512-bit and 256-bit vectors by 32-bit index with `i32scatter_ps`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `i32scatter_ps`

```rust
/// Scatter single-precision (32-bit) floating-point elements from a into memory using 32-bit indices. 32-bit elements are stored at addresses starting at base_addr and offset by each 32-bit element in vindex (each index is scaled by the factor in scale). scale should be 1, 2, 4 or 8.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_i32scatter_ps&expand=3050)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub unsafe fn _mm512_i32scatter_ps(
    slice: *mut f32,
    offsets: __m512i,
    src: __m512,
    const SCALE: i32,
);

/// Scatter single-precision (32-bit) floating-point elements from a into memory using 32-bit indices. 32-bit elements are stored at addresses starting at base_addr and offset by each 32-bit element in vindex (each index is scaled by the factor in scale) subject to mask k (elements are not stored when the corresponding mask bit is not set). scale should be 1, 2, 4 or 8.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_i32scatter_ps&expand=3051)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub unsafe fn _mm512_mask_i32scatter_ps(
    slice: *mut f32,
    mask: __mmask16,
    offsets: __m512i,
    src: __m512,
    const SCALE: i32,
);

/// Stores 8 single-precision (32-bit) floating-point elements from a to memory starting at location base_addr
/// at packed 32-bit integer indices stored in vindex scaled by scale
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm256_i32scatter_ps)
// Stable since 1.89.0
#[target_feature(enable = "avx512f,avx512vl")]
pub unsafe fn _mm256_i32scatter_ps(
    base_addr: *mut f32,
    vindex: __m256i,
    a: __m256,
    const SCALE: i32,
);
```

```rust
/// Stores 8 single-precision (32-bit) floating-point elements from a to memory starting at location base_addr
/// at packed 32-bit integer indices stored in vindex scaled by scale using writemask k (elements whose corresponding
/// mask bit is not set are not written to memory).
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm256_mask_i32scatter_ps)
// Stable since 1.89.0
#[target_feature(enable = "avx512f,avx512vl")]
pub unsafe fn _mm256_mask_i32scatter_ps(
    base_addr: *mut f32,
    k: __mmask8,
    vindex: __m256i,
    a: __m256,
    const SCALE: i32,
);
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L17529).
