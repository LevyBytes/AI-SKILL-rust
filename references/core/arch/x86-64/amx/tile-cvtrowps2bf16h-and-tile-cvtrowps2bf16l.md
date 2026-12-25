# AMX: a tile row of `f32` to BF16 with `_tile_cvtrowps2bf16h`, `_tile_cvtrowps2bf16hi`, `_tile_cvtrowps2bf16l` and `_tile_cvtrowps2bf16li`

AMX intrinsics, `std::arch::x86_64`. Nightly-only: `x86_amx_intrinsics`.

## `tile_cvtrowps2bf16h`

```rust
/// Moves a row from a tile register to a zmm register, converting the packed single-precision (32-bit)
/// floating-point elements to packed BF16 (16-bit) floating-point elements. The resulting
/// 16-bit elements are placed in the high 16-bits within each 32-bit element of the returned vector.
#[target_feature(enable = "amx-avx512,avx10.2")]
pub unsafe fn _tile_cvtrowps2bf16h(const TILE: i32, row: u32) -> __m512bh;

/// Moves a row from a tile register to a zmm register, converting the packed single-precision (32-bit)
/// floating-point elements to packed BF16 (16-bit) floating-point elements. The resulting
/// 16-bit elements are placed in the high 16-bits within each 32-bit element of the returned vector.
/// The shape of the tile is specified in the struct of [`__tile1024i`]. The register of the tile is allocated by the compiler.
#[target_feature(enable = "amx-avx512,avx10.2")]
pub unsafe fn __tile_cvtrowps2bf16h(src: __tile1024i, row: u32) -> __m512bh;
```

## `tile_cvtrowps2bf16hi`

```rust
/// Moves a row from a tile register to a zmm register, converting the packed single-precision (32-bit)
/// floating-point elements to packed BF16 (16-bit) floating-point elements. The resulting
/// 16-bit elements are placed in the high 16-bits within each 32-bit element of the returned vector.
#[target_feature(enable = "amx-avx512,avx10.2")]
pub unsafe fn _tile_cvtrowps2bf16hi(const TILE: i32, const ROW: i32) -> __m512bh;
```

## `tile_cvtrowps2bf16l`

```rust
/// Moves a row from a tile register to a zmm register, converting the packed single-precision (32-bit)
/// floating-point elements to packed BF16 (16-bit) floating-point elements. The resulting
/// 16-bit elements are placed in the low 16-bits within each 32-bit element of the returned vector.
#[target_feature(enable = "amx-avx512,avx10.2")]
pub unsafe fn _tile_cvtrowps2bf16l(const TILE: i32, row: u32) -> __m512bh;

/// Moves a row from a tile register to a zmm register, converting the packed single-precision (32-bit)
/// floating-point elements to packed BF16 (16-bit) floating-point elements. The resulting
/// 16-bit elements are placed in the low 16-bits within each 32-bit element of the returned vector.
/// The shape of the tile is specified in the struct of [`__tile1024i`]. The register of the tile is allocated by the compiler.
#[target_feature(enable = "amx-avx512,avx10.2")]
pub unsafe fn __tile_cvtrowps2bf16l(src: __tile1024i, row: u32) -> __m512bh;
```

## `tile_cvtrowps2bf16li`

```rust
/// Moves a row from a tile register to a zmm register, converting the packed single-precision (32-bit)
/// floating-point elements to packed BF16 (16-bit) floating-point elements. The resulting
/// 16-bit elements are placed in the low 16-bits within each 32-bit element of the returned vector.
#[target_feature(enable = "amx-avx512,avx10.2")]
pub unsafe fn _tile_cvtrowps2bf16li(const TILE: i32, const ROW: i32) -> __m512bh;
```

Source: [`amx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86_64/amx.rs#L778).
