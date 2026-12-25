# Hexagon scalar: reading a bit field with `extract` and `extractu`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `extract`

```rust
/// `Rd32=extract(Rs32,#u5,#U5)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_extract_RII(rs: i32, const IU5: u32, const IU5_2: u32) -> i32;

/// `Rd32=extract(Rs32,Rtt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_extract_RP(rs: i32, rtt: i64) -> i32;

/// `Rdd32=extract(Rss32,#u6,#U6)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_extract_PII(rss: i64, const IU6: u32, const IU6_2: u32) -> i64;

/// `Rdd32=extract(Rss32,Rtt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_extract_PP(rss: i64, rtt: i64) -> i64;
```

## `extractu`

```rust
/// `Rd32=extractu(Rs32,#u5,#U5)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_extractu_RII(rs: i32, const IU5: u32, const IU5_2: u32) -> i32;

/// `Rd32=extractu(Rs32,Rtt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_extractu_RP(rs: i32, rtt: i64) -> i32;

/// `Rdd32=extractu(Rss32,#u6,#U6)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_extractu_PII(rss: i64, const IU6: u32, const IU6_2: u32) -> i64;

/// `Rdd32=extractu(Rss32,Rtt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_extractu_PP(rss: i64, rtt: i64) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L11009).
