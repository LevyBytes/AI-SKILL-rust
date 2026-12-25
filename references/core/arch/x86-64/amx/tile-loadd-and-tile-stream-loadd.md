# AMX: loading a tile with `_tile_loadd`, `__tile_loadd`, `_tile_stream_loadd` and `__tile_stream_loadd`

AMX intrinsics, `std::arch::x86_64`. Nightly-only: `x86_amx_intrinsics`.

## `tile_loadd`

```rust
/// Load tile rows from memory specified by base address and stride into destination tile dst using the tile configuration previously configured via [`_tile_loadconfig`].
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_tile_loadd&ig_expand=6877)
#[target_feature(enable = "amx-tile")]
pub unsafe fn _tile_loadd(const DST: i32, base: *const u8, stride: usize);

/// Load tile rows from memory specified by base address and stride into destination tile dst. The shape
/// of the tile is specified in the struct of [`__tile1024i`]. The register of the tile is allocated by the compiler.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=__tile_loadd&ig_expand=6877)
#[target_feature(enable = "amx-tile")]
pub unsafe fn __tile_loadd(dst: *mut __tile1024i, base: *const u8, stride: usize);
```

## `tile_stream_loadd`

```rust
/// Load tile rows from memory specified by base address and stride into destination tile dst using the tile configuration
/// previously configured via [`_tile_loadconfig`]. This intrinsic provides a hint to the implementation that the data will
/// likely not be reused in the near future and the data caching can be optimized accordingly.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_tile_stream_loadd&ig_expand=6883)
#[target_feature(enable = "amx-tile")]
pub unsafe fn _tile_stream_loadd(const DST: i32, base: *const u8, stride: usize);

/// Load tile rows from memory specified by base address and stride into destination tile dst. The shape
/// of the tile is specified in the struct of [`__tile1024i`]. The register of the tile is allocated by the compiler.
/// This intrinsic provides a hint to the implementation that the data will likely not be reused in the
/// near future and the data caching can be optimized accordingly.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=__tile_stream_loadd&ig_expand=6883)
#[target_feature(enable = "amx-tile")]
pub unsafe fn __tile_stream_loadd(dst: *mut __tile1024i, base: *const u8, stride: usize);
```

Source: [`amx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86_64/amx.rs#L62).
