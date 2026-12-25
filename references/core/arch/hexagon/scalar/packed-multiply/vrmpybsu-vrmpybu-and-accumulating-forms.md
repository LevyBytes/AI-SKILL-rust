# Hexagon scalar: reducing byte products with `vrmpybsu`, `vrmpybu`, `vrmpybsuacc` and `vrmpybuacc`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vrmpybsu`

```rust
/// `Rdd32=vrmpybsu(Rss32,Rtt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vrmpybsu_PP(rss: i64, rtt: i64) -> i64;
```

## `vrmpybu`

```rust
/// `Rdd32=vrmpybu(Rss32,Rtt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vrmpybu_PP(rss: i64, rtt: i64) -> i64;
```

## `vrmpybsuacc`

```rust
/// `Rxx32+=vrmpybsu(Rss32,Rtt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vrmpybsuacc_PP(rxx: i64, rss: i64, rtt: i64) -> i64;
```

## `vrmpybuacc`

```rust
/// `Rxx32+=vrmpybu(Rss32,Rtt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vrmpybuacc_PP(rxx: i64, rss: i64, rtt: i64) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L8847).
