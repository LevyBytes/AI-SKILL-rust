# Hexagon scalar: logical right shifts with `lsr`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `lsr`

```rust
/// `Rdd32=lsr(Rss32,#u6)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_lsr_PI(rss: i64, const IU6: u32) -> i64;

/// `Rd32=lsr(Rs32,#u5)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_lsr_RI(rs: i32, const IU5: u32) -> i32;

/// `Rdd32=lsr(Rss32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_lsr_PR(rss: i64, rt: i32) -> i64;

/// `Rd32=lsr(Rs32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_lsr_RR(rs: i32, rt: i32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L10061).
