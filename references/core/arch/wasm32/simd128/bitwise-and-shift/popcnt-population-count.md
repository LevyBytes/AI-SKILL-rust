# WebAssembly SIMD population count: `i8x16_popcnt`

SIMD128 intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.54.0 unless an entry says otherwise.

## `popcnt`

```rust
/// Count the number of bits set to one within each lane.
// Also named u8x16_popcnt
#[target_feature(enable = "simd128")]
pub fn i8x16_popcnt(v: v128) -> v128;
```

Source: [`simd128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/simd128.rs#L2231).
