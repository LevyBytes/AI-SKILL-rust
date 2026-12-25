# Hexagon scalar: splitting a word at a bit position with `bitsplit`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `bitsplit`

```rust
/// `Rdd32=bitsplit(Rs32,Rt32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_bitsplit_RR(rs: i32, rt: i32) -> i64;

/// `Rdd32=bitsplit(Rs32,#u5)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_bitsplit_RI(rs: i32, const IU5: u32) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L3601).
