# NVPTX aborting a kernel: `trap` and `__assert_fail`

NVPTX intrinsics, `std::arch::nvptx`. Nightly-only: `stdarch_nvptx`.

## `trap`

```rust
/// Generates the trap instruction `TRAP`
pub unsafe fn trap() -> !;
```

## `__assert_fail`

```rust
/// Syscall to be used whenever the *assert expression produces a `false` value*.
///
/// Syscall arguments:
/// * `message`: The pointer to the string that should be output.
/// * `file`: The pointer to the file name string associated with the assert.
/// * `line`: The line number associated with the assert.
/// * `function`: The pointer to the function name string associated with the assert.
///
/// Source:
/// [PTX Interoperability](https://docs.nvidia.com/cuda/ptx-writers-guide-to-interoperability/index.html#system-calls).
pub unsafe fn __assert_fail(
    message: *const u8,
    file: *const u8,
    line: u32,
    function: *const u8,
);
```

Source: [`nvptx`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/nvptx/mod.rs#L147).
