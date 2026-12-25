# AMX: storing a tile with `_tile_stored` and `__tile_stored`

AMX intrinsics, `std::arch::x86_64`. Nightly-only: `x86_amx_intrinsics`.

## `tile_stored`

```rust
/// Store the tile specified by src to memory specified by base address and stride using the tile configuration previously configured via [`_tile_loadconfig`].
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_tile_stored&ig_expand=6881)
#[target_feature(enable = "amx-tile")]
pub unsafe fn _tile_stored(const DST: i32, base: *mut u8, stride: usize);

/// Store the tile specified by src to memory specified by base address and stride. The shape of the tile
/// is specified in the struct of [`__tile1024i`]. The register of the tile is allocated by the compiler.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=__tile_stored&ig_expand=6881)
#[target_feature(enable = "amx-tile")]
pub unsafe fn __tile_stored(base: *mut u8, stride: usize, src: __tile1024i);
```

Source: [`amx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86_64/amx.rs#L98).
