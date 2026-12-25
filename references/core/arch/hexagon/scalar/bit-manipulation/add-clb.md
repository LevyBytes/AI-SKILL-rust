# Hexagon scalar: leading-bit count plus an immediate with `add_clb`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `add_clb`

```rust
/// `Rd32=add(clb(Rs32),#s6)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_add_clb_RI(rs: i32, const IS6: i32) -> i32;

/// `Rd32=add(clb(Rss32),#s6)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_add_clb_PI(rss: i64, const IS6: i32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L10972).
