# WebAssembly SIMD pairwise widening add: `i16x8_extadd_pairwise_i8x16`, `i32x4_extadd_pairwise_i16x8` and the unsigned forms

SIMD128 intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.54.0 unless an entry says otherwise.

## `extadd_pairwise_i8x16`

```rust
/// Integer extended pairwise addition producing extended results
/// (twice wider results than the inputs).
#[target_feature(enable = "simd128")]
pub fn i16x8_extadd_pairwise_i8x16(a: v128) -> v128;
```

## `extadd_pairwise_u8x16`

```rust
/// Integer extended pairwise addition producing extended results
/// (twice wider results than the inputs).
// Also named u16x8_extadd_pairwise_u8x16
#[target_feature(enable = "simd128")]
pub fn i16x8_extadd_pairwise_u8x16(a: v128) -> v128;
```

## `extadd_pairwise_i16x8`

```rust
/// Integer extended pairwise addition producing extended results
/// (twice wider results than the inputs).
#[target_feature(enable = "simd128")]
pub fn i32x4_extadd_pairwise_i16x8(a: v128) -> v128;
```

## `extadd_pairwise_u16x8`

```rust
/// Integer extended pairwise addition producing extended results
/// (twice wider results than the inputs).
// Also named u32x4_extadd_pairwise_u16x8
#[target_feature(enable = "simd128")]
pub fn i32x4_extadd_pairwise_u16x8(a: v128) -> v128;
```

Source: [`simd128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/simd128.rs#L2530).
