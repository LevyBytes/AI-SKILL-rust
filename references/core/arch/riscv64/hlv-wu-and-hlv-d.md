# RV64 loads from guest memory: `hlv_wu` and `hlv_d`

RV64 hypervisor intrinsics, `std::arch::riscv64`. Nightly-only: `riscv_ext_intrinsics`.

## `hlv_wu`

```rust
/// Loads virtual machine memory by unsigned word integer
///
/// This instruction performs an explicit memory access as though `V=1`;
/// i.e., with the address translation and protection, and the endianness, that apply to memory
/// accesses in either VS-mode or VU-mode.
///
/// This operation is not available under RV32 base instruction set.
///
/// This function is unsafe for it accesses the virtual supervisor or user via a `HLV.WU`
/// instruction which is effectively a dereference to any memory address.
pub unsafe fn hlv_wu(src: *const u32) -> u32;
```

## `hlv_d`

```rust
/// Loads virtual machine memory by double integer
///
/// This instruction performs an explicit memory access as though `V=1`;
/// i.e., with the address translation and protection, and the endianness, that apply to memory
/// accesses in either VS-mode or VU-mode.
///
/// This operation is not available under RV32 base instruction set.
///
/// This function is unsafe for it accesses the virtual supervisor or user via a `HLV.D`
/// instruction which is effectively a dereference to any memory address.
pub unsafe fn hlv_d(src: *const i64) -> i64;
```

Source: [`riscv64`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/riscv64/mod.rs#L21).
