# WebAssembly SIMD bit select: `v128_bitselect`

SIMD128 intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.54.0 unless an entry says otherwise.

## `bitselect`

```rust
/// Use the bitmask in `c` to select bits from `v1` when 1 and `v2` when 0.
#[target_feature(enable = "simd128")]
pub fn v128_bitselect(v1: v128, v2: v128, c: v128) -> v128;
```

Source: [`simd128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/simd128.rs#L2187).
