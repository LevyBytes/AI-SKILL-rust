# WebAssembly SIMD branch tests: `v128_any_true` and `i8x16_all_true` to `i64x2_all_true`

SIMD128 intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.54.0 unless an entry says otherwise.

## `any_true`

```rust
/// Returns `true` if any bit in `a` is set, or `false` otherwise.
#[target_feature(enable = "simd128")]
pub fn v128_any_true(a: v128) -> bool;
```

## `all_true`

```rust
/// Returns true if all lanes are non-zero, false otherwise.
// Also named u8x16_all_true
#[target_feature(enable = "simd128")]
pub fn i8x16_all_true(a: v128) -> bool;

/// Returns true if all lanes are non-zero, false otherwise.
// Also named u16x8_all_true
#[target_feature(enable = "simd128")]
pub fn i16x8_all_true(a: v128) -> bool;

/// Returns true if all lanes are non-zero, false otherwise.
// Also named u32x4_all_true
#[target_feature(enable = "simd128")]
pub fn i32x4_all_true(a: v128) -> bool;

/// Returns true if all lanes are non-zero, false otherwise.
// Also named u64x2_all_true
#[target_feature(enable = "simd128")]
pub fn i64x2_all_true(a: v128) -> bool;
```

Source: [`simd128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/simd128.rs#L2197).
