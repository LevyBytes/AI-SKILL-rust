# Offload intrinsics: `offload` and `offload_get_num_devices`

## `offload`

```rust
pub const fn offload<F, T: Tuple, R>(
    f: F,
    workgroup_dim: [u32; 3],
    thread_dim: [u32; 3],
    dyn_cache: u32,
    device_id: i32,
    args: T,
) -> R
```

`std::intrinsics::offload`, also `core::intrinsics::offload`. Nightly-only: `core_intrinsics`.

Generates the LLVM body of a wrapper function to offload a kernel `f`.

Type Parameters:

- `F`: The kernel to offload. Must be a function item.
- `T`: A tuple of arguments passed to `f`.
- `R`: The return type of the kernel.

Arguments:

- `f`: The kernel function to offload.
- `workgroup_dim`: A 3D size specifying the number of workgroups to launch.
- `thread_dim`: A 3D size specifying the number of threads per workgroup.
- `dyn_cache`: The amount of dynamic shared memory to request for the kernel.
- `device_id`: The device to offload to. Use `-1` to select the default device.
- `args`: A tuple of arguments forwarded to `f`.

Example usage (pseudocode):

```rust,ignore
fn kernel(x: *mut [f64; 128]) {
    core::intrinsics::offload(kernel_1, [256, 1, 1], [32, 1, 1], 0, -1, (x,))
}

#[cfg(target_os = "linux")]
extern "C" {
    pub fn kernel_1(array_b: *mut [f64; 128]);
}

#[cfg(not(target_os = "linux"))]
#[rustc_offload_kernel]
extern "gpu-kernel" fn kernel_1(x: *mut [f64; 128]) {
    unsafe { (*x)[0] = 21.0 };
}
```

For reference, see the Clang documentation on offloading:
<https://clang.llvm.org/docs/OffloadingDesign.html>.

## `offload_get_num_devices`

```rust
pub const fn offload_get_num_devices() -> i32
```

`std::intrinsics::offload_get_num_devices`, also `core::intrinsics::offload_get_num_devices`. Nightly-only: `core_intrinsics`.

Returns the number of offload devices available on the system.

Use this to discover which `device_id` values are valid to pass to
[`offload`](#offload). Devices are numbered from `0` to the returned value minus one.

Returns `0` if no offloading devices are present.

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L3810).
