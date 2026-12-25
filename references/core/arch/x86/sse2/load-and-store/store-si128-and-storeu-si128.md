# SSE2: storing a `__m128i` with `_mm_store_si128` and `_mm_storeu_si128`

SSE2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `store_si128`

```rust
/// Stores 128-bits of integer data from `a` into memory.
///
/// `mem_addr` must be aligned on a 16-byte boundary.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_store_si128)
#[target_feature(enable = "sse2")]
pub unsafe fn _mm_store_si128(mem_addr: *mut __m128i, a: __m128i);
```

## `storeu_si128`

```rust
/// Stores 128-bits of integer data from `a` into memory.
///
/// `mem_addr` does not need to be aligned on any particular boundary.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_storeu_si128)
#[target_feature(enable = "sse2")]
pub unsafe fn _mm_storeu_si128(mem_addr: *mut __m128i, a: __m128i);
```

Source: [`sse2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse2.rs#L1390).
