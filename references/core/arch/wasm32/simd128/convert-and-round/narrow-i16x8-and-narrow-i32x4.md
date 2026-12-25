# WebAssembly SIMD narrowing: `i8x16_narrow_i16x8`, `u8x16_narrow_i16x8`, `i16x8_narrow_i32x4` and `u16x8_narrow_i32x4`

SIMD128 intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.54.0 unless an entry says otherwise.

## `narrow_i16x8`

```rust
/// Converts two input vectors into a smaller lane vector by narrowing each
/// lane.
///
/// Signed saturation to 0x7f or 0x80 is used and the input lanes are always
/// interpreted as signed integers.
#[target_feature(enable = "simd128")]
pub fn i8x16_narrow_i16x8(a: v128, b: v128) -> v128;

/// Converts two input vectors into a smaller lane vector by narrowing each
/// lane.
///
/// Signed saturation to 0x00 or 0xff is used and the input lanes are always
/// interpreted as signed integers.
#[target_feature(enable = "simd128")]
pub fn u8x16_narrow_i16x8(a: v128, b: v128) -> v128;
```

## `narrow_i32x4`

```rust
/// Converts two input vectors into a smaller lane vector by narrowing each
/// lane.
///
/// Signed saturation to 0x7fff or 0x8000 is used and the input lanes are always
/// interpreted as signed integers.
#[target_feature(enable = "simd128")]
pub fn i16x8_narrow_i32x4(a: v128, b: v128) -> v128;

/// Converts two input vectors into a smaller lane vector by narrowing each
/// lane.
///
/// Signed saturation to 0x0000 or 0xffff is used and the input lanes are always
/// interpreted as signed integers.
#[target_feature(enable = "simd128")]
pub fn u16x8_narrow_i32x4(a: v128, b: v128) -> v128;
```

Source: [`simd128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/simd128.rs#L2275).
