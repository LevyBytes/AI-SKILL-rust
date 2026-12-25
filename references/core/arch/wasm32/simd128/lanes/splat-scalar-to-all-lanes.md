# WebAssembly SIMD broadcast: `i8x16_splat` to `f64x2_splat`

SIMD128 intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.54.0 unless an entry says otherwise.

## `splat`

```rust
/// Creates a vector with identical lanes.
///
/// Constructs a vector with `x` replicated to all 16 lanes.
#[target_feature(enable = "simd128")]
pub fn i8x16_splat(a: i8) -> v128;

/// Creates a vector with identical lanes.
///
/// Constructs a vector with `x` replicated to all 16 lanes.
#[target_feature(enable = "simd128")]
pub fn u8x16_splat(a: u8) -> v128;

/// Creates a vector with identical lanes.
///
/// Construct a vector with `x` replicated to all 8 lanes.
#[target_feature(enable = "simd128")]
pub fn i16x8_splat(a: i16) -> v128;

/// Creates a vector with identical lanes.
///
/// Construct a vector with `x` replicated to all 8 lanes.
#[target_feature(enable = "simd128")]
pub fn u16x8_splat(a: u16) -> v128;

/// Creates a vector with identical lanes.
///
/// Constructs a vector with `x` replicated to all 4 lanes.
#[target_feature(enable = "simd128")]
pub fn i32x4_splat(a: i32) -> v128;

/// Creates a vector with identical lanes.
///
/// Constructs a vector with `x` replicated to all 4 lanes.
#[target_feature(enable = "simd128")]
pub fn u32x4_splat(a: u32) -> v128;
```

```rust
/// Creates a vector with identical lanes.
///
/// Construct a vector with `x` replicated to all 2 lanes.
#[target_feature(enable = "simd128")]
pub fn i64x2_splat(a: i64) -> v128;

/// Creates a vector with identical lanes.
///
/// Construct a vector with `x` replicated to all 2 lanes.
#[target_feature(enable = "simd128")]
pub fn u64x2_splat(a: u64) -> v128;

/// Creates a vector with identical lanes.
///
/// Constructs a vector with `x` replicated to all 4 lanes.
#[target_feature(enable = "simd128")]
pub fn f32x4_splat(a: f32) -> v128;

/// Creates a vector with identical lanes.
///
/// Constructs a vector with `x` replicated to all 2 lanes.
#[target_feature(enable = "simd128")]
pub fn f64x2_splat(a: f64) -> v128;
```

Source: [`simd128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/simd128.rs#L1318).
