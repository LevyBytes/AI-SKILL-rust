# Hexagon scalar: complex multiply of words by halfwords with `cmpyrwh` and `cmpyiwh`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `cmpyrwh`

```rust
/// `Rd32=cmpyrwh(Rss32,Rt32):<<1:rnd:sat`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_cmpyrwh_PR_s1_rnd_sat(rss: i64, rt: i32) -> i32;

/// `Rd32=cmpyrwh(Rss32,Rt32*):<<1:rnd:sat`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_cmpyrwh_PR_conj_s1_rnd_sat(rss: i64, rt: i32) -> i32;
```

## `cmpyiwh`

```rust
/// `Rd32=cmpyiwh(Rss32,Rt32):<<1:rnd:sat`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_cmpyiwh_PR_s1_rnd_sat(rss: i64, rt: i32) -> i32;

/// `Rd32=cmpyiwh(Rss32,Rt32*):<<1:rnd:sat`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_cmpyiwh_PR_conj_s1_rnd_sat(rss: i64, rt: i32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L8431).
