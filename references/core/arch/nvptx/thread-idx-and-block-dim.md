# NVPTX thread index and block size: `_thread_idx_x`, `_y`, `_z` and `_block_dim_x`, `_y`, `_z`

NVPTX intrinsics, `std::arch::nvptx`. Nightly-only: `stdarch_nvptx`.

## `_thread_idx_x`

```rust
/// x-th thread index.
pub unsafe fn _thread_idx_x() -> u32;
```

## `_thread_idx_y`

```rust
/// y-th thread index.
pub unsafe fn _thread_idx_y() -> u32;
```

## `_thread_idx_z`

```rust
/// z-th thread index.
pub unsafe fn _thread_idx_z() -> u32;
```

## `_block_dim_x`

```rust
/// x-th thread-block dimension.
pub unsafe fn _block_dim_x() -> u32;
```

## `_block_dim_y`

```rust
/// y-th thread-block dimension.
pub unsafe fn _block_dim_y() -> u32;
```

## `_block_dim_z`

```rust
/// z-th thread-block dimension.
pub unsafe fn _block_dim_z() -> u32;
```

Source: [`nvptx`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/nvptx/mod.rs#L126).
