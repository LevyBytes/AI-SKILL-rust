# AVX-512F: loading 512 bits of integer data with `load_si512` and `loadu_si512`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `load_si512`

```rust
/// Load 512-bits of integer data from memory into dst. mem_addr must be aligned on a 64-byte boundary or a general-protection exception may be generated.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_load_si512&expand=3345)
#[target_feature(enable = "avx512f")]
pub unsafe fn _mm512_load_si512(mem_addr: *const __m512i) -> __m512i;
```

## `loadu_si512`

```rust
/// Load 512-bits of integer data from memory into dst. mem_addr does not need to be aligned on any particular boundary.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_loadu_si512&expand=3420)
#[target_feature(enable = "avx512f")]
pub unsafe fn _mm512_loadu_si512(mem_addr: *const __m512i) -> __m512i;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L36120).
