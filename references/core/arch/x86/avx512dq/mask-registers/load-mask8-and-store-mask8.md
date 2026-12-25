# AVX-512DQ: `_load_mask8` and `_store_mask8`

AVX-512DQ intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0 unless an entry says otherwise.

## `load_mask8`

```rust
/// Load 8-bit mask from memory
///
/// [Intel's Documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_load_mask8&ig_expand=3999)
// Stable since 1.89.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512dq")]
pub unsafe fn _load_mask8(mem_addr: *const __mmask8) -> __mmask8;
```

## `store_mask8`

```rust
/// Store 8-bit mask to memory
///
/// [Intel's Documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_store_mask8&ig_expand=6468)
// Stable since 1.89.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512dq")]
pub unsafe fn _store_mask8(mem_addr: *mut __mmask8, a: __mmask8);
```

Source: [`avx512dq.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512dq.rs#L4879).
