# Hexagon scalar: packed minimum with `vminb`, `vminub`, `vminh`, `vminuh`, `vminw` and `vminuw`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vminb`

```rust
/// `Rdd32=vminb(Rtt32,Rss32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vminb_PP(rtt: i64, rss: i64) -> i64;
```

## `vminub`

```rust
/// `Rdd32=vminub(Rtt32,Rss32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vminub_PP(rtt: i64, rss: i64) -> i64;
```

## `vminh`

```rust
/// `Rdd32=vminh(Rtt32,Rss32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vminh_PP(rtt: i64, rss: i64) -> i64;
```

## `vminuh`

```rust
/// `Rdd32=vminuh(Rtt32,Rss32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vminuh_PP(rtt: i64, rss: i64) -> i64;
```

## `vminw`

```rust
/// `Rdd32=vminw(Rtt32,Rss32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vminw_PP(rtt: i64, rss: i64) -> i64;
```

## `vminuw`

```rust
/// `Rdd32=vminuw(Rtt32,Rss32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vminuw_PP(rtt: i64, rss: i64) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L3271).
