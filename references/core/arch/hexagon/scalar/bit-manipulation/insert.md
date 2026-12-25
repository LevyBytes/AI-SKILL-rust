# Hexagon scalar: writing a bit field with `insert`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `insert`

```rust
/// `Rx32=insert(Rs32,#u5,#U5)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_insert_RII(rx: i32, rs: i32, const IU5: u32, const IU5_2: u32) -> i32;

/// `Rx32=insert(Rs32,Rtt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_insert_RP(rx: i32, rs: i32, rtt: i64) -> i32;

/// `Rxx32=insert(Rss32,#u6,#U6)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_insert_PII(rxx: i64, rss: i64, const IU6: u32, const IU6_2: u32) -> i64;

/// `Rxx32=insert(Rss32,Rtt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_insert_PP(rxx: i64, rss: i64, rtt: i64) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L9846).
