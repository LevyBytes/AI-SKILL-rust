# Hexagon scalar: rotate then AND, OR or XOR with `roland`, `rolor` and `rolxacc`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `roland`

```rust
/// `Rxx32&=rol(Rss32,#u6)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
/// Requires: V60
pub unsafe fn Q6_P_roland_PI(rxx: i64, rss: i64, const IU6: u32) -> i64;

/// `Rx32&=rol(Rs32,#u5)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
/// Requires: V60
pub unsafe fn Q6_R_roland_RI(rx: i32, rs: i32, const IU5: u32) -> i32;
```

## `rolor`

```rust
/// `Rxx32|=rol(Rss32,#u6)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
/// Requires: V60
pub unsafe fn Q6_P_rolor_PI(rxx: i64, rss: i64, const IU6: u32) -> i64;

/// `Rx32|=rol(Rs32,#u5)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
/// Requires: V60
pub unsafe fn Q6_R_rolor_RI(rx: i32, rs: i32, const IU5: u32) -> i32;
```

## `rolxacc`

```rust
/// `Rxx32^=rol(Rss32,#u6)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
/// Requires: V60
pub unsafe fn Q6_P_rolxacc_PI(rxx: i64, rss: i64, const IU6: u32) -> i64;

/// `Rx32^=rol(Rs32,#u5)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
/// Requires: V60
pub unsafe fn Q6_R_rolxacc_RI(rx: i32, rs: i32, const IU5: u32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L11464).
