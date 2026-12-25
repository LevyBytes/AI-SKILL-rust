# Hexagon scalar: packed absolute values with `vabsh` and `vabsw`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vabsh`

```rust
/// `Rdd32=vabsh(Rss32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vabsh_P(rss: i64) -> i64;

/// `Rdd32=vabsh(Rss32):sat`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vabsh_P_sat(rss: i64) -> i64;
```

## `vabsw`

```rust
/// `Rdd32=vabsw(Rss32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vabsw_P(rss: i64) -> i64;

/// `Rdd32=vabsw(Rss32):sat`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vabsw_P_sat(rss: i64) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L2842).
