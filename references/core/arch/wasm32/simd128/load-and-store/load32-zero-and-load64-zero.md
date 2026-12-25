# WebAssembly SIMD load of one value with zeros: `v128_load32_zero` and `v128_load64_zero`

SIMD128 intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.54.0 unless an entry says otherwise.

## `load32_zero`

```rust
/// Load a 32-bit element into the low bits of the vector and sets all other
/// bits to zero.
///
/// This intrinsic is provided for completeness and is equivalent to `u32x4(*m,
/// 0, 0, 0)` (which doesn't require `unsafe`).
///
/// # Unsafety
///
/// This intrinsic is unsafe because it takes a raw pointer as an argument, and
/// the pointer must be valid to load 4 bytes from. Note that there is no
/// alignment requirement on this pointer since this intrinsic performs a
/// 1-aligned load.
#[target_feature(enable = "simd128")]
pub unsafe fn v128_load32_zero(m: *const u32) -> v128;
```

## `load64_zero`

```rust
/// Load a 64-bit element into the low bits of the vector and sets all other
/// bits to zero.
///
/// This intrinsic is provided for completeness and is equivalent to
/// `u64x2_replace_lane::<0>(u64x2(0, 0), *m)` (which doesn't require `unsafe`).
///
/// # Unsafety
///
/// This intrinsic is unsafe because it takes a raw pointer as an argument, and
/// the pointer must be valid to load 8 bytes from. Note that there is no
/// alignment requirement on this pointer since this intrinsic performs a
/// 1-aligned load.
#[target_feature(enable = "simd128")]
pub unsafe fn v128_load64_zero(m: *const u64) -> v128;
```

Source: [`simd128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/simd128.rs#L385).
