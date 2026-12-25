# AVX-512BW: `_load_mask32`, `_load_mask64`, `_store_mask32` and `_store_mask64`

AVX-512BW intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `load_mask32`

```rust
/// Load 32-bit mask from memory into k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_load_mask32&expand=3317)
#[target_feature(enable = "avx512bw")]
pub unsafe fn _load_mask32(mem_addr: *const __mmask32) -> __mmask32;
```

## `load_mask64`

```rust
/// Load 64-bit mask from memory into k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_load_mask64&expand=3318)
#[target_feature(enable = "avx512bw")]
pub unsafe fn _load_mask64(mem_addr: *const __mmask64) -> __mmask64;
```

## `store_mask32`

```rust
/// Store 32-bit mask from a into memory.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_store_mask32&expand=5577)
#[target_feature(enable = "avx512bw")]
pub unsafe fn _store_mask32(mem_addr: *mut __mmask32, a: __mmask32);
```

## `store_mask64`

```rust
/// Store 64-bit mask from a into memory.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_store_mask64&expand=5578)
#[target_feature(enable = "avx512bw")]
pub unsafe fn _store_mask64(mem_addr: *mut __mmask64, a: __mmask64);
```

Source: [`avx512bw.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512bw.rs#L10508).
