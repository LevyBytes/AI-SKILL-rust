# Hexagon scalar: choosing a word by predicate with `Q6_R_mux_pRR`, `Q6_R_mux_pRI`, `Q6_R_mux_pIR` and `Q6_R_mux_pII`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `Q6_R_mux_pRR`

```rust
/// `Rd32=mux(Pu4,Rs32,Rt32)`
///
/// Instruction Type: ALU32_3op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_mux_pRR(pu: i32, rs: i32, rt: i32) -> i32;
```

## `Q6_R_mux_pRI`

```rust
/// `Rd32=mux(Pu4,Rs32,#s8)`
///
/// Instruction Type: ALU32_2op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_mux_pRI(pu: i32, rs: i32, const IS8: i32) -> i32;
```

## `Q6_R_mux_pIR`

```rust
/// `Rd32=mux(Pu4,#s8,Rs32)`
///
/// Instruction Type: ALU32_2op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_mux_pIR(pu: i32, const IS8: i32, rs: i32) -> i32;
```

## `Q6_R_mux_pII`

```rust
/// `Rd32=mux(Pu4,#s8,#S8)`
///
/// Instruction Type: ALU32_2op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_mux_pII(pu: i32, const IS8: i32, const IS8_2: i32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L4449).
