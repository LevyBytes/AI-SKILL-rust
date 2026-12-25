# AMD GPU wavefront index and size: `wave_id`, `s_get_waveid_in_workgroup` and `wavefrontsize`

AMD GPU intrinsics, `std::arch::amdgpu`. Nightly-only: `stdarch_amdgpu`.

## `wavefrontsize`

```rust
/// Returns the number of threads in a wavefront.
///
/// Is always a power of 2.
pub fn wavefrontsize() -> u32;
```

## `s_get_waveid_in_workgroup`

```rust
/// Get the index of the current wavefront in the workgroup.
pub fn s_get_waveid_in_workgroup() -> u32;
```

## `wave_id`

```rust
/// Get the index of the current wavefront in the workgroup.
pub fn wave_id() -> u32;
```

Source: [`amdgpu`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/amdgpu/mod.rs#L240).
