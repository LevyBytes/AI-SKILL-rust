# AVX-512 VP2INTERSECT on 32-bit lanes: `_mm_2intersect_epi32`, `_mm256_2intersect_epi32` and `_mm512_2intersect_epi32`

AVX-512 VP2INTERSECT intrinsics, `std::arch::x86` and `x86_64`. Nightly-only: `stdarch_x86_avx512vp2intersect`.

## `2intersect_epi32`

```rust
/// Compute intersection of packed 32-bit integer vectors a and b,
/// and store indication of match in the corresponding bit of two mask registers
/// specified by k1 and k2. A match in corresponding elements of a and b is
/// indicated by a set bit in the corresponding bit of the mask registers.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_2intersect_epi32&expand=0)
#[target_feature(enable = "avx512vp2intersect,avx512vl")]
pub unsafe fn _mm_2intersect_epi32(
    a: __m128i,
    b: __m128i,
    k1: *mut __mmask8,
    k2: *mut __mmask8,
);

/// Compute intersection of packed 32-bit integer vectors a and b,
/// and store indication of match in the corresponding bit of two mask registers
/// specified by k1 and k2. A match in corresponding elements of a and b is
/// indicated by a set bit in the corresponding bit of the mask registers.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm256_2intersect_epi32&expand=0)
#[target_feature(enable = "avx512vp2intersect,avx512vl")]
pub unsafe fn _mm256_2intersect_epi32(
    a: __m256i,
    b: __m256i,
    k1: *mut __mmask8,
    k2: *mut __mmask8,
);
```

```rust
/// Compute intersection of packed 32-bit integer vectors a and b,
/// and store indication of match in the corresponding bit of two mask registers
/// specified by k1 and k2. A match in corresponding elements of a and b is
/// indicated by a set bit in the corresponding bit of the mask registers.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm512_2intersect_epi32&expand=0)
#[target_feature(enable = "avx512vp2intersect,avx512f")]
pub unsafe fn _mm512_2intersect_epi32(
    a: __m512i,
    b: __m512i,
    k1: *mut __mmask16,
    k2: *mut __mmask16,
);
```

Source: [`avx512vp2intersect.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512vp2intersect.rs#L18).
