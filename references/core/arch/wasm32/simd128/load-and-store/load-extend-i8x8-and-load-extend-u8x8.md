# WebAssembly SIMD load of bytes as 16-bit lanes: `i16x8_load_extend_i8x8` and `i16x8_load_extend_u8x8`

SIMD128 intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.54.0 unless an entry says otherwise.

## `load_extend_i8x8`

```rust
/// Load eight 8-bit integers and sign extend each one to a 16-bit lane
///
/// # Unsafety
///
/// This intrinsic is unsafe because it takes a raw pointer as an argument, and
/// the pointer must be valid to load 8 bytes from. Note that there is no
/// alignment requirement on this pointer since this intrinsic performs a
/// 1-aligned load.
#[target_feature(enable = "simd128")]
pub unsafe fn i16x8_load_extend_i8x8(m: *const i8) -> v128;
```

## `load_extend_u8x8`

```rust
/// Load eight 8-bit integers and zero extend each one to a 16-bit lane
///
/// # Unsafety
///
/// This intrinsic is unsafe because it takes a raw pointer as an argument, and
/// the pointer must be valid to load 8 bytes from. Note that there is no
/// alignment requirement on this pointer since this intrinsic performs a
/// 1-aligned load.
// Also named u16x8_load_extend_u8x8
#[target_feature(enable = "simd128")]
pub unsafe fn i16x8_load_extend_u8x8(m: *const u8) -> v128;
```

Source: [`simd128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/simd128.rs#L180).
