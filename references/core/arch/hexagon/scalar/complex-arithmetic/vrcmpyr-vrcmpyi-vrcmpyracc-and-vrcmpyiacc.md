# Hexagon scalar: reducing complex products with `vrcmpyr`, `vrcmpyi`, `vrcmpyracc` and `vrcmpyiacc`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vrcmpyr`

```rust
/// `Rdd32=vrcmpyr(Rss32,Rtt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vrcmpyr_PP(rss: i64, rtt: i64) -> i64;

/// `Rdd32=vrcmpyr(Rss32,Rtt32*)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vrcmpyr_PP_conj(rss: i64, rtt: i64) -> i64;
```

## `vrcmpyi`

```rust
/// `Rdd32=vrcmpyi(Rss32,Rtt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vrcmpyi_PP(rss: i64, rtt: i64) -> i64;

/// `Rdd32=vrcmpyi(Rss32,Rtt32*)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vrcmpyi_PP_conj(rss: i64, rtt: i64) -> i64;
```

## `vrcmpyracc`

```rust
/// `Rxx32+=vrcmpyr(Rss32,Rtt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vrcmpyracc_PP(rxx: i64, rss: i64, rtt: i64) -> i64;

/// `Rxx32+=vrcmpyr(Rss32,Rtt32*)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vrcmpyracc_PP_conj(rxx: i64, rss: i64, rtt: i64) -> i64;
```

## `vrcmpyiacc`

```rust
/// `Rxx32+=vrcmpyi(Rss32,Rtt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vrcmpyiacc_PP(rxx: i64, rss: i64, rtt: i64) -> i64;

/// `Rxx32+=vrcmpyi(Rss32,Rtt32*)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vrcmpyiacc_PP_conj(rxx: i64, rss: i64, rtt: i64) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L8277).
