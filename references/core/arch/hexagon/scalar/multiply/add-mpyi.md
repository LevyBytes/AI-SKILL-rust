# Hexagon scalar: add a product to an operand with `add_mpyi`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `add_mpyi`

```rust
/// `Rd32=add(#u6,mpyi(Rs32,#U6))`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_add_mpyi_IRI(const IU6: u32, rs: i32, const IU6_2: u32) -> i32;

/// `Rd32=add(Ru32,mpyi(Rs32,#u6))`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_add_mpyi_RRI(ru: i32, rs: i32, const IU6: u32) -> i32;

/// `Rd32=add(Ru32,mpyi(#u6:2,Rs32))`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_add_mpyi_RIR(ru: i32, const IU6_2: u32, rs: i32) -> i32;

/// `Rd32=add(#u6,mpyi(Rs32,Rt32))`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_add_mpyi_IRR(const IU6: u32, rs: i32, rt: i32) -> i32;

/// `Ry32=add(Ru32,mpyi(Ry32,Rs32))`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_add_mpyi_RRR(ru: i32, ry: i32, rs: i32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L8465).
