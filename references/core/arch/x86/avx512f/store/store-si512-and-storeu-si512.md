# AVX-512F: storing 512 bits of integer data with `store_si512` and `storeu_si512`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `store_si512`

```rust
/// Store 512-bits of integer data from a into memory. mem_addr must be aligned on a 64-byte boundary or a general-protection exception may be generated.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_store_si512&expand=5598)
#[target_feature(enable = "avx512f")]
pub unsafe fn _mm512_store_si512(mem_addr: *mut __m512i, a: __m512i);
```

## `storeu_si512`

```rust
/// Store 512-bits of integer data from a into memory. mem_addr does not need to be aligned on any particular boundary.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_storeu_si512&expand=5657)
#[target_feature(enable = "avx512f")]
pub unsafe fn _mm512_storeu_si512(mem_addr: *mut __m512i, a: __m512i);
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L36135).
