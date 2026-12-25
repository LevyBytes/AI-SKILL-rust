# AMX: a tile row of `i32` to `f32` with `_tile_cvtrowd2ps`, `__tile_cvtrowd2ps` and `_tile_cvtrowd2psi`

AMX intrinsics, `std::arch::x86_64`. Nightly-only: `x86_amx_intrinsics`.

## `tile_cvtrowd2ps`

```rust
/// Moves a row from a tile register to a zmm register, converting the packed 32-bit signed integer
/// elements to packed single-precision (32-bit) floating-point elements.
#[target_feature(enable = "amx-avx512,avx10.2")]
pub unsafe fn _tile_cvtrowd2ps(const TILE: i32, row: u32) -> __m512;

/// Moves a row from a tile register to a zmm register, converting the packed 32-bit signed integer
/// elements to packed single-precision (32-bit) floating-point elements.
/// The shape of the tile is specified in the struct of [`__tile1024i`]. The register of the tile is allocated by the compiler.
#[target_feature(enable = "amx-avx512,avx10.2")]
pub unsafe fn __tile_cvtrowd2ps(src: __tile1024i, row: u32) -> __m512;
```

## `tile_cvtrowd2psi`

```rust
/// Moves a row from a tile register to a zmm register, converting the packed 32-bit signed integer
/// elements to packed single-precision (32-bit) floating-point elements.
#[target_feature(enable = "amx-avx512,avx10.2")]
pub unsafe fn _tile_cvtrowd2psi(const TILE: i32, const ROW: i32) -> __m512;
```

Source: [`amx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86_64/amx.rs#L645).
