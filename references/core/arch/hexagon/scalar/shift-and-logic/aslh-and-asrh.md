# Hexagon scalar: shifts by a halfword with `aslh` and `asrh`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `aslh`

```rust
/// `Rd32=aslh(Rs32)`
///
/// Instruction Type: ALU32_2op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_aslh_R(rs: i32) -> i32;
```

## `asrh`

```rust
/// `Rd32=asrh(Rs32)`
///
/// Instruction Type: ALU32_2op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_asrh_R(rs: i32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L2118).
