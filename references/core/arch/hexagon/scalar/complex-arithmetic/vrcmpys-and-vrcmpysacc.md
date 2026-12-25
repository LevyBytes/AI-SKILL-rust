# Hexagon scalar: reducing complex multiply by a scalar register with `vrcmpys` and `vrcmpysacc`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vrcmpys`

```rust
/// `Rdd32=vrcmpys(Rss32,Rt32):<<1:sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT0123
pub unsafe fn Q6_P_vrcmpys_PR_s1_sat(rss: i64, rt: i32) -> i64;

/// `Rd32=vrcmpys(Rss32,Rt32):<<1:rnd:sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_vrcmpys_PR_s1_rnd_sat(rss: i64, rt: i32) -> i32;
```

## `vrcmpysacc`

```rust
/// `Rxx32+=vrcmpys(Rss32,Rt32):<<1:sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT0123
pub unsafe fn Q6_P_vrcmpysacc_PR_s1_sat(rxx: i64, rss: i64, rt: i32) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L8310).
