# AMX: loading read-shared rows with `_tile_loaddrs`, `__tile_loaddrs`, `_tile_stream_loaddrs` and `__tile_stream_loaddrs`

AMX intrinsics, `std::arch::x86_64`. Nightly-only: `x86_amx_intrinsics`.

## `tile_loaddrs`

```rust
/// Load tile rows from memory specified by base address and stride into destination tile dst
/// using the tile configuration previously configured via [`_tile_loadconfig`].
/// Additionally, this intrinsic indicates the source memory location is likely to become
/// read-shared by multiple processors, i.e., read in the future by at least one other processor
/// before it is written, assuming it is ever written in the future.
#[target_feature(enable = "amx-movrs")]
pub unsafe fn _tile_loaddrs(const DST: i32, base: *const u8, stride: usize);

/// Load tile rows from memory specified by base address and stride into destination tile dst.
/// The shape of the tile is specified in the struct of [`__tile1024i`]. The register of the tile is allocated by the compiler.
/// Additionally, this intrinsic indicates the source memory location is likely to become
/// read-shared by multiple processors, i.e., read in the future by at least one other processor
/// before it is written, assuming it is ever written in the future.
#[target_feature(enable = "amx-movrs")]
pub unsafe fn __tile_loaddrs(dst: *mut __tile1024i, base: *const u8, stride: usize);
```

## `tile_stream_loaddrs`

```rust
/// Load tile rows from memory specified by base address and stride into destination tile dst
/// using the tile configuration previously configured via [`_tile_loadconfig`].
/// Provides a hint to the implementation that the data would be reused but does not need
/// to be resident in the nearest cache levels.
/// Additionally, this intrinsic indicates the source memory location is likely to become
/// read-shared by multiple processors, i.e., read in the future by at least one other processor
/// before it is written, assuming it is ever written in the future.
#[target_feature(enable = "amx-movrs")]
pub unsafe fn _tile_stream_loaddrs(const DST: i32, base: *const u8, stride: usize);

/// Load tile rows from memory specified by base address and stride into destination tile dst.
/// The shape of the tile is specified in the struct of [`__tile1024i`]. The register of the tile is allocated by the compiler.
/// Provides a hint to the implementation that the data would be reused but does not need
/// to be resident in the nearest cache levels.
/// Additionally, this intrinsic indicates the source memory location is likely to become
/// read-shared by multiple processors, i.e., read in the future by at least one other processor
/// before it is written, assuming it is ever written in the future.
#[target_feature(enable = "amx-movrs")]
pub unsafe fn __tile_stream_loaddrs(dst: *mut __tile1024i, base: *const u8, stride: usize);
```

Source: [`amx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86_64/amx.rs#L582).
