# Hexagon scalar: three-operand sums with `add_add` and `add_sub`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `add_add`

```rust
/// `Rd32=add(Rs32,add(Ru32,#s6))`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_add_add_RRI(rs: i32, ru: i32, const IS6: i32) -> i32;
```

## `add_sub`

```rust
/// `Rd32=add(Rs32,sub(#s6,Ru32))`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_add_sub_RIR(rs: i32, const IS6: i32, ru: i32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L10903).
