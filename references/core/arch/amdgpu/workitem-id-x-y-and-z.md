# AMD GPU work-item ids: `workitem_id_x`, `workitem_id_y` and `workitem_id_z`

AMD GPU intrinsics, `std::arch::amdgpu`. Nightly-only: `stdarch_amdgpu`.

## `workitem_id_x`

```rust
/// Returns the x coordinate of the workitem index within the workgroup.
pub fn workitem_id_x() -> u32;
```

## `workitem_id_y`

```rust
/// Returns the y coordinate of the workitem index within the workgroup.
pub fn workitem_id_y() -> u32;
```

## `workitem_id_z`

```rust
/// Returns the z coordinate of the workitem index within the workgroup.
pub fn workitem_id_z() -> u32;
```

Source: [`amdgpu`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/amdgpu/mod.rs#L187).
