# WebAssembly SIMD bitwise logic: `v128_and`, `v128_or`, `v128_xor`, `v128_not` and `v128_andnot`

SIMD128 intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.54.0 unless an entry says otherwise.

## `not`

```rust
/// Flips each bit of the 128-bit input vector.
#[target_feature(enable = "simd128")]
pub fn v128_not(a: v128) -> v128;
```

## `and`

```rust
/// Performs a bitwise and of the two input 128-bit vectors, returning the
/// resulting vector.
#[target_feature(enable = "simd128")]
pub fn v128_and(a: v128, b: v128) -> v128;
```

## `andnot`

```rust
/// Bitwise AND of bits of `a` and the logical inverse of bits of `b`.
///
/// This operation is equivalent to `v128.and(a, v128.not(b))`
#[target_feature(enable = "simd128")]
pub fn v128_andnot(a: v128, b: v128) -> v128;
```

## `or`

```rust
/// Performs a bitwise or of the two input 128-bit vectors, returning the
/// resulting vector.
#[target_feature(enable = "simd128")]
pub fn v128_or(a: v128, b: v128) -> v128;
```

## `xor`

```rust
/// Performs a bitwise xor of the two input 128-bit vectors, returning the
/// resulting vector.
#[target_feature(enable = "simd128")]
pub fn v128_xor(a: v128, b: v128) -> v128;
```

Source: [`simd128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/simd128.rs#L2126).
