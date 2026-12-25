# AMD GPU workgroup and dispatch ids: `workgroup_id_x`, `workgroup_id_y`, `workgroup_id_z` and `dispatch_id`

AMD GPU intrinsics, `std::arch::amdgpu`. Nightly-only: `stdarch_amdgpu`.

## `workgroup_id_x`

```rust
/// Returns the x coordinate of the workgroup index within the dispatch.
pub fn workgroup_id_x() -> u32;
```

## `workgroup_id_y`

```rust
/// Returns the y coordinate of the workgroup index within the dispatch.
pub fn workgroup_id_y() -> u32;
```

## `workgroup_id_z`

```rust
/// Returns the z coordinate of the workgroup index within the dispatch.
pub fn workgroup_id_z() -> u32;
```

## `dispatch_id`

```rust
/// Returns the id of the dispatch that is currently executed.
pub fn dispatch_id() -> u64;
```

Source: [`amdgpu`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/amdgpu/mod.rs#L206).
