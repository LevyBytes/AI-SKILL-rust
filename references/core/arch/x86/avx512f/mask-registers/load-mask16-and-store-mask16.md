# AVX-512F: loading and storing a mask with `_load_mask16` and `_store_mask16`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `load_mask16`

```rust
/// Load 16-bit mask from memory
///
/// [Intel's Documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_load_mask16)
#[target_feature(enable = "avx512f")]
pub unsafe fn _load_mask16(mem_addr: *const __mmask16) -> __mmask16;
```

## `store_mask16`

```rust
/// Store 16-bit mask to memory
///
/// [Intel's Documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_store_mask16)
#[target_feature(enable = "avx512f")]
pub unsafe fn _store_mask16(mem_addr: *mut __mmask16, a: __mmask16);
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L30532).
