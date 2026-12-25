# Hexagon scalar: rotates with `rol`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `rol`

```rust
/// `Rdd32=rol(Rss32,#u6)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
/// Requires: V60
pub unsafe fn Q6_P_rol_PI(rss: i64, const IU6: u32) -> i64;

/// `Rd32=rol(Rs32,#u5)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
/// Requires: V60
pub unsafe fn Q6_R_rol_RI(rs: i32, const IU5: u32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L11434).
