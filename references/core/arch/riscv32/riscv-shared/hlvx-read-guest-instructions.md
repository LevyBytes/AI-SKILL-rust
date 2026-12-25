# RISC-V reads of guest instructions: `hlvx_hu` and `hlvx_wu`

RISC-V privileged, hint and hypervisor intrinsics, `std::arch::riscv32` and `riscv64`. Nightly-only: `riscv_ext_intrinsics`.

## `hlvx_hu`

```rust
/// Accesses virtual machine instruction by unsigned half integer
///
/// This instruction performs an explicit memory access as though `V=1`;
/// the memory being read must be executable in both stages of address translation,
/// but read permission is not required.
///
/// This function is unsafe for it accesses the virtual supervisor or user via a `HLVX.HU`
/// instruction which is effectively a dereference to any memory address.
pub unsafe fn hlvx_hu(src: *const u16) -> u16;
```

## `hlvx_wu`

```rust
/// Accesses virtual machine instruction by unsigned word integer
///
/// This instruction performs an explicit memory access as though `V=1`;
/// the memory being read must be executable in both stages of address translation,
/// but read permission is not required.
///
/// This function is unsafe for it accesses the virtual supervisor or user via a `HLVX.WU`
/// instruction which is effectively a dereference to any memory address.
pub unsafe fn hlvx_wu(src: *const u32) -> u32;
```

Source: [`riscv_shared`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/riscv_shared/mod.rs#L326).
