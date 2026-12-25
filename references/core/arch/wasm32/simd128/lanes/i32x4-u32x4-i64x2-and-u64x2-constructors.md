# WebAssembly SIMD vector of words or doublewords: `i32x4`, `u32x4`, `i64x2` and `u64x2`

SIMD128 intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.54.0 unless an entry says otherwise.

## `i32x4`

```rust
/// Materializes a SIMD value from the provided operands.
///
/// If possible this will generate a `v128.const` instruction, otherwise it may
/// be lowered to a sequence of instructions to materialize the vector value.
// Stable since 1.54.0; const since 1.54.0
#[target_feature(enable = "simd128")]
pub const fn i32x4(a0: i32, a1: i32, a2: i32, a3: i32) -> v128;
```

## `u32x4`

```rust
/// Materializes a SIMD value from the provided operands.
///
/// If possible this will generate a `v128.const` instruction, otherwise it may
/// be lowered to a sequence of instructions to materialize the vector value.
// Stable since 1.54.0; const since 1.54.0
#[target_feature(enable = "simd128")]
pub const fn u32x4(a0: u32, a1: u32, a2: u32, a3: u32) -> v128;
```

## `i64x2`

```rust
/// Materializes a SIMD value from the provided operands.
///
/// If possible this will generate a `v128.const` instruction, otherwise it may
/// be lowered to a sequence of instructions to materialize the vector value.
// Stable since 1.54.0; const since 1.54.0
#[target_feature(enable = "simd128")]
pub const fn i64x2(a0: i64, a1: i64) -> v128;
```

## `u64x2`

```rust
/// Materializes a SIMD value from the provided operands.
///
/// If possible this will generate a `v128.const` instruction, otherwise it may
/// be lowered to a sequence of instructions to materialize the vector value.
// Stable since 1.54.0; const since 1.54.0
#[target_feature(enable = "simd128")]
pub const fn u64x2(a0: u64, a1: u64) -> v128;
```

Source: [`simd128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/simd128.rs#L739).
