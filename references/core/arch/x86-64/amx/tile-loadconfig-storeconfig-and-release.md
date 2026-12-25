# AMX: tile configuration with `_tile_loadconfig`, `_tile_storeconfig` and `_tile_release`

AMX intrinsics, `std::arch::x86_64`. Nightly-only: `x86_amx_intrinsics`.

## `tile_loadconfig`

````rust
/// Load tile configuration from a 64-byte memory location specified by `mem_addr`.
/// The tile configuration format is specified below, and includes the tile type pallette,
/// the number of bytes per row, and the number of rows. If the specified pallette_id is zero,
/// that signifies the init state for both the tile config and the tile data, and the tiles are zeroed.
/// Any invalid configurations will result in #GP fault.
///
/// ```intel
/// //	format of memory payload. each field is a byte.
/// 	 0: palette
/// 	 1: start_row
///   2-15: reserved, must be zero
///  16-17: tile0.colsb
///  18-19: tile1.colsb
///  20-21: tile2.colsb
/// 		...
///  30-31: tile7.colsb
///  32-47: reserved, must be zero
/// 	48: tile0.rows
/// 	49: tile1.rows
/// 	50: tile2.rows
/// 		 ...
/// 	55: tile7.rows
///  56-63: reserved, must be zero
/// ```
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_tile_loadconfig&ig_expand=6875)
#[target_feature(enable = "amx-tile")]
pub unsafe fn _tile_loadconfig(mem_addr: *const u8);
````

## `tile_storeconfig`

```rust
/// Stores the current tile configuration to a 64-byte memory location specified by `mem_addr`.
/// The tile configuration format is as specified in [`_tile_loadconfig`], and includes the tile type pallette,
/// the number of bytes per row, and the number of rows. If tiles are not configured, all zeroes will be stored to memory.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_tile_storeconfig&ig_expand=6879)
#[target_feature(enable = "amx-tile")]
pub unsafe fn _tile_storeconfig(mem_addr: *mut u8);
```

## `tile_release`

```rust
/// Release the tile configuration to return to the init state, which releases all storage it currently holds.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_tile_release&ig_expand=6878)
#[target_feature(enable = "amx-tile")]
pub unsafe fn _tile_release();
```

Source: [`amx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86_64/amx.rs#L37).
