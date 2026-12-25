# RV64 store to guest memory: `hsv_d`

RV64 hypervisor intrinsics, `std::arch::riscv64`. Nightly-only: `riscv_ext_intrinsics`.

## `hsv_d`

```rust
/// Stores virtual machine memory by double integer
///
/// This instruction performs an explicit memory access as though `V=1`;
/// i.e., with the address translation and protection, and the endianness, that apply to memory
/// accesses in either VS-mode or VU-mode.
///
/// This function is unsafe for it accesses the virtual supervisor or user via a `HSV.D`
/// instruction which is effectively a dereference to any memory address.
pub unsafe fn hsv_d(dst: *mut i64, src: i64);
```

Source: [`riscv64`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/riscv64/mod.rs#L65).
