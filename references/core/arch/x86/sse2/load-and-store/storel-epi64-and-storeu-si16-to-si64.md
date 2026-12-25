# SSE2: partial integer stores `_mm_storel_epi64`, `_mm_storeu_si16`, `_mm_storeu_si32` and `_mm_storeu_si64`

SSE2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `storel_epi64`

```rust
/// Stores the lower 64-bit integer `a` to a memory location.
///
/// `mem_addr` does not need to be aligned on any particular boundary.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_storel_epi64)
#[target_feature(enable = "sse2")]
pub unsafe fn _mm_storel_epi64(mem_addr: *mut __m128i, a: __m128i);
```

## `storeu_si16`

```rust
/// Store 16-bit integer from the first element of a into memory.
///
/// `mem_addr` does not need to be aligned on any particular boundary.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_storeu_si16)
// Stable since 1.82.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "sse2")]
pub unsafe fn _mm_storeu_si16(mem_addr: *mut u8, a: __m128i);
```

## `storeu_si32`

```rust
/// Store 32-bit integer from the first element of a into memory.
///
/// `mem_addr` does not need to be aligned on any particular boundary.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_storeu_si32)
// Stable since 1.82.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "sse2")]
pub unsafe fn _mm_storeu_si32(mem_addr: *mut u8, a: __m128i);
```

## `storeu_si64`

```rust
/// Store 64-bit integer from the first element of a into memory.
///
/// `mem_addr` does not need to be aligned on any particular boundary.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_storeu_si64)
// Stable since 1.82.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "sse2")]
pub unsafe fn _mm_storeu_si64(mem_addr: *mut u8, a: __m128i);
```

Source: [`sse2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse2.rs#L1417).
