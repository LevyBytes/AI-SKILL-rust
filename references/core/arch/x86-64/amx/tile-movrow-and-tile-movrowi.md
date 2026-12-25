# AMX: copying one tile row into a vector with `_tile_movrow`, `__tile_movrow` and `_tile_movrowi`

AMX intrinsics, `std::arch::x86_64`. Nightly-only: `x86_amx_intrinsics`.

## `tile_movrow`

```rust
/// Moves one row of tile data into a zmm vector register
#[target_feature(enable = "amx-avx512,avx10.2")]
pub unsafe fn _tile_movrow(const TILE: i32, row: u32) -> __m512i;

/// Moves one row of tile data into a zmm vector register
/// The shape of the tile is specified in the struct of [`__tile1024i`]. The register of the tile is allocated by the compiler.
#[target_feature(enable = "amx-avx512,avx10.2")]
pub unsafe fn __tile_movrow(src: __tile1024i, row: u32) -> __m512i;
```

## `tile_movrowi`

```rust
/// Moves one row of tile data into a zmm vector register
#[target_feature(enable = "amx-avx512,avx10.2")]
pub unsafe fn _tile_movrowi(const TILE: i32, const ROW: i32) -> __m512i;
```

Source: [`amx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86_64/amx.rs#L866).
