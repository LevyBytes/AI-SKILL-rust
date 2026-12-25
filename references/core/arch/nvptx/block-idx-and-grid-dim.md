# NVPTX block index and grid size: `_block_idx_x`, `_y`, `_z` and `_grid_dim_x`, `_y`, `_z`

NVPTX intrinsics, `std::arch::nvptx`. Nightly-only: `stdarch_nvptx`.

## `_block_idx_x`

```rust
/// x-th thread-block index.
pub unsafe fn _block_idx_x() -> u32;
```

## `_block_idx_y`

```rust
/// y-th thread-block index.
pub unsafe fn _block_idx_y() -> u32;
```

## `_block_idx_z`

```rust
/// z-th thread-block index.
pub unsafe fn _block_idx_z() -> u32;
```

## `_grid_dim_x`

```rust
/// x-th block-grid dimension.
pub unsafe fn _grid_dim_x() -> u32;
```

## `_grid_dim_y`

```rust
/// y-th block-grid dimension.
pub unsafe fn _grid_dim_y() -> u32;
```

## `_grid_dim_z`

```rust
/// z-th block-grid dimension.
pub unsafe fn _grid_dim_z() -> u32;
```

Source: [`nvptx`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/nvptx/mod.rs#L84).
