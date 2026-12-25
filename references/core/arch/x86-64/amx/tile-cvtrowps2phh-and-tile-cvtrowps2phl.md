# AMX: a tile row of `f32` to half precision with `_tile_cvtrowps2phh`, `_tile_cvtrowps2phhi`, `_tile_cvtrowps2phl` and `_tile_cvtrowps2phli`

AMX intrinsics, `std::arch::x86_64`. Nightly-only: `x86_amx_intrinsics`.

## `tile_cvtrowps2phh`

```rust
/// Moves a row from a tile register to a zmm register, converting the packed single-precision (32-bit)
/// floating-point elements to packed half-precision (16-bit) floating-point elements. The resulting
/// 16-bit elements are placed in the high 16-bits within each 32-bit element of the returned vector.
#[target_feature(enable = "amx-avx512,avx10.2")]
pub unsafe fn _tile_cvtrowps2phh(const TILE: i32, row: u32) -> __m512h;

/// Moves a row from a tile register to a zmm register, converting the packed single-precision (32-bit)
/// floating-point elements to packed half-precision (16-bit) floating-point elements. The resulting
/// 16-bit elements are placed in the high 16-bits within each 32-bit element of the returned vector.
/// The shape of the tile is specified in the struct of [`__tile1024i`]. The register of the tile is allocated by the compiler.
#[target_feature(enable = "amx-avx512,avx10.2")]
pub unsafe fn __tile_cvtrowps2phh(src: __tile1024i, row: u32) -> __m512h;
```

## `tile_cvtrowps2phhi`

```rust
/// Moves a row from a tile register to a zmm register, converting the packed single-precision (32-bit)
/// floating-point elements to packed half-precision (16-bit) floating-point elements. The resulting
/// 16-bit elements are placed in the high 16-bits within each 32-bit element of the returned vector.
#[target_feature(enable = "amx-avx512,avx10.2")]
pub unsafe fn _tile_cvtrowps2phhi(const TILE: i32, const ROW: i32) -> __m512h;
```

## `tile_cvtrowps2phl`

```rust
/// Moves a row from a tile register to a zmm register, converting the packed single-precision (32-bit)
/// floating-point elements to packed half-precision (16-bit) floating-point elements. The resulting
/// 16-bit elements are placed in the low 16-bits within each 32-bit element of the returned vector.
#[target_feature(enable = "amx-avx512,avx10.2")]
pub unsafe fn _tile_cvtrowps2phl(const TILE: i32, row: u32) -> __m512h;

/// Moves a row from a tile register to a zmm register, converting the packed single-precision (32-bit)
/// floating-point elements to packed half-precision (16-bit) floating-point elements. The resulting
/// 16-bit elements are placed in the low 16-bits within each 32-bit element of the returned vector.
/// The shape of the tile is specified in the struct of [`__tile1024i`]. The register of the tile is allocated by the compiler.
#[target_feature(enable = "amx-avx512,avx10.2")]
pub unsafe fn __tile_cvtrowps2phl(src: __tile1024i, row: u32) -> __m512h;
```

## `tile_cvtrowps2phli`

```rust
/// Moves a row from a tile register to a zmm register, converting the packed single-precision (32-bit)
/// floating-point elements to packed half-precision (16-bit) floating-point elements. The resulting
/// 16-bit elements are placed in the low 16-bits within each 32-bit element of the returned vector.
#[target_feature(enable = "amx-avx512,avx10.2")]
pub unsafe fn _tile_cvtrowps2phli(const TILE: i32, const ROW: i32) -> __m512h;
```

Source: [`amx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86_64/amx.rs#L688).
