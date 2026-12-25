# RISC-V carry-less multiply: `clmul`, `clmulh` and `clmulr`

RISC-V bit manipulation intrinsics, `std::arch::riscv32` and `riscv64`. Nightly-only: `riscv_ext_intrinsics`.

## `clmul`

```rust
/// Carry-less multiply (low-part)
///
/// clmul produces the lower half of the 2·XLEN carry-less product.
///
/// Source: RISC-V Bit-Manipulation ISA-extensions
///
/// Version: v1.0.0
///
/// Section: 2.11
#[target_feature(enable = "zbkc")]
pub fn clmul(rs1: usize, rs2: usize) -> usize;
```

## `clmulh`

```rust
/// Carry-less multiply (high-part)
///
/// clmulh produces the upper half of the 2·XLEN carry-less product.
///
/// Source: RISC-V Bit-Manipulation ISA-extensions
///
/// Version: v1.0.0
///
/// Section: 2.12
#[target_feature(enable = "zbkc")]
pub fn clmulh(rs1: usize, rs2: usize) -> usize;
```

## `clmulr`

```rust
/// Carry-less multiply (reversed)
///
/// clmulr produces bits 2·XLEN−2:XLEN-1 of the 2·XLEN carry-less product.
///
/// Source: RISC-V Bit-Manipulation ISA-extensions
///
/// Version: v1.0.0
///
/// Section: 2.13
#[target_feature(enable = "zbc")]
pub fn clmulr(rs1: usize, rs2: usize) -> usize;
```

Source: [`zb.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/riscv_shared/zb.rs#L74).
