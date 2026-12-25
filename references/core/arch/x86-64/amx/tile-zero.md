# AMX: clearing a tile with `_tile_zero` and `__tile_zero`

AMX intrinsics, `std::arch::x86_64`. Nightly-only: `x86_amx_intrinsics`.

## `tile_zero`

```rust
/// Zero the tile specified by `tdest`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_tile_zero&ig_expand=6885)
#[target_feature(enable = "amx-tile")]
pub unsafe fn _tile_zero(const DST: i32);

/// Zero the tile specified by `dst`. The shape of the tile is specified in the struct of [`__tile1024i`].
/// The register of the tile is allocated by the compiler.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=__tile_zero&ig_expand=6885)
#[target_feature(enable = "amx-tile")]
pub unsafe fn __tile_zero(dst: *mut __tile1024i);
```

Source: [`amx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86_64/amx.rs#L152).
