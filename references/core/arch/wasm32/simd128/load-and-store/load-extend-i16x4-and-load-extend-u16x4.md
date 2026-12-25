# WebAssembly SIMD load of halfwords as 32-bit lanes: `i32x4_load_extend_i16x4` and `i32x4_load_extend_u16x4`

SIMD128 intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.54.0 unless an entry says otherwise.

## `load_extend_i16x4`

```rust
/// Load four 16-bit integers and sign extend each one to a 32-bit lane
///
/// # Unsafety
///
/// This intrinsic is unsafe because it takes a raw pointer as an argument, and
/// the pointer must be valid to load 8 bytes from. Note that there is no
/// alignment requirement on this pointer since this intrinsic performs a
/// 1-aligned load.
#[target_feature(enable = "simd128")]
pub unsafe fn i32x4_load_extend_i16x4(m: *const i16) -> v128;
```

## `load_extend_u16x4`

```rust
/// Load four 16-bit integers and zero extend each one to a 32-bit lane
///
/// # Unsafety
///
/// This intrinsic is unsafe because it takes a raw pointer as an argument, and
/// the pointer must be valid to load 8 bytes from. Note that there is no
/// alignment requirement on this pointer since this intrinsic performs a
/// 1-aligned load.
// Also named u32x4_load_extend_u16x4
#[target_feature(enable = "simd128")]
pub unsafe fn i32x4_load_extend_u16x4(m: *const u16) -> v128;
```

Source: [`simd128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/simd128.rs#L219).
