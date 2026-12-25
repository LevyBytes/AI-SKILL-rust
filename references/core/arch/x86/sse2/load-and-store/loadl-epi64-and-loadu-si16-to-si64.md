# SSE2: partial integer loads `_mm_loadl_epi64`, `_mm_loadu_si16`, `_mm_loadu_si32` and `_mm_loadu_si64`

SSE2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `loadl_epi64`

```rust
/// Loads 64-bit integer from memory into first element of returned vector.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_loadl_epi64)
#[target_feature(enable = "sse2")]
pub unsafe fn _mm_loadl_epi64(mem_addr: *const __m128i) -> __m128i;
```

## `loadu_si16`

```rust
/// Loads unaligned 16-bits of integer data from memory into new vector.
///
/// `mem_addr` does not need to be aligned on any particular boundary.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_loadu_si16)
// Stable since 1.82.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "sse2")]
pub unsafe fn _mm_loadu_si16(mem_addr: *const u8) -> __m128i;
```

## `loadu_si32`

```rust
/// Loads unaligned 32-bits of integer data from memory into new vector.
///
/// `mem_addr` does not need to be aligned on any particular boundary.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_loadu_si32)
// Stable since 1.82.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "sse2")]
pub unsafe fn _mm_loadu_si32(mem_addr: *const u8) -> __m128i;
```

## `loadu_si64`

```rust
/// Loads unaligned 64-bits of integer data from memory into new vector.
///
/// `mem_addr` does not need to be aligned on any particular boundary.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_loadu_si64)
// Stable since 1.46.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "sse2")]
pub unsafe fn _mm_loadu_si64(mem_addr: *const u8) -> __m128i;
```

Source: [`sse2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse2.rs#L1308).
