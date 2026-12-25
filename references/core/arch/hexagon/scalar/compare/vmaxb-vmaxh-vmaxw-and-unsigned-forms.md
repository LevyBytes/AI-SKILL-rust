# Hexagon scalar: packed maximum with `vmaxb`, `vmaxub`, `vmaxh`, `vmaxuh`, `vmaxw` and `vmaxuw`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vmaxb`

```rust
/// `Rdd32=vmaxb(Rtt32,Rss32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vmaxb_PP(rtt: i64, rss: i64) -> i64;
```

## `vmaxub`

```rust
/// `Rdd32=vmaxub(Rtt32,Rss32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vmaxub_PP(rtt: i64, rss: i64) -> i64;
```

## `vmaxh`

```rust
/// `Rdd32=vmaxh(Rtt32,Rss32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vmaxh_PP(rtt: i64, rss: i64) -> i64;
```

## `vmaxuh`

```rust
/// `Rdd32=vmaxuh(Rtt32,Rss32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vmaxuh_PP(rtt: i64, rss: i64) -> i64;
```

## `vmaxw`

```rust
/// `Rdd32=vmaxw(Rtt32,Rss32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vmaxw_PP(rtt: i64, rss: i64) -> i64;
```

## `vmaxuw`

```rust
/// `Rdd32=vmaxuw(Rtt32,Rss32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vmaxuw_PP(rtt: i64, rss: i64) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L3205).
