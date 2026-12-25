# Hexagon scalar: reducing halfword products with `vrmpyh` and `vrmpyhacc`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vrmpyh`

```rust
/// `Rdd32=vrmpyh(Rss32,Rtt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vrmpyh_PP(rss: i64, rtt: i64) -> i64;
```

## `vrmpyhacc`

```rust
/// `Rxx32+=vrmpyh(Rss32,Rtt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vrmpyhacc_PP(rxx: i64, rss: i64, rtt: i64) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L8343).
