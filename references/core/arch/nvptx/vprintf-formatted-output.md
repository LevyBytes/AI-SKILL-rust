# NVPTX printing from a kernel: `vprintf`

NVPTX intrinsics, `std::arch::nvptx`. Nightly-only: `stdarch_nvptx`.

## `vprintf`

````rust
/// Print formatted output from a kernel to a host-side output stream.
///
/// Syscall arguments:
/// * `status`: The status value that is returned by `vprintf`.
/// * `format`: A pointer to the format specifier input (uses common `printf` format).
/// * `valist`: A pointer to the valist input.
///
/// ```ignore (available only for nvptx)
/// # use std::mem::transmute;
/// #[repr(C)]
/// struct PrintArgs(f32, f32, f32, i32);
///
/// let a = 0.1f32;
/// let b = 0.2f32;
/// vprintf(
///     "int(%f + %f) = int(%f) = %d\n".as_ptr(),
///     transmute(&PrintArgs(a, b, a + b, (a + b) as i32)),
/// );
/// ```
///
/// Sources:
/// [Programming Guide](https://docs.nvidia.com/cuda/cuda-c-programming-guide/index.html#formatted-output),
/// [PTX Interoperability](https://docs.nvidia.com/cuda/ptx-writers-guide-to-interoperability/index.html#system-calls).
pub unsafe extern "C" fn vprintf(format: *const u8, valist: *const c_void) -> i32;
````

Source: [`nvptx`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/nvptx/mod.rs#L177).
