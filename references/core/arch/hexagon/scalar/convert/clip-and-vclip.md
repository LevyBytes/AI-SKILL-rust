# Hexagon scalar: clipping to a range with `clip` and `vclip`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vclip`

```rust
/// `Rdd32=vclip(Rss32,#u5)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
/// Requires: V67, Audio
pub unsafe fn Q6_P_vclip_PI(rss: i64, const IU5: u32) -> i64;
```

## `clip`

```rust
/// `Rd32=clip(Rs32,#u5)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
/// Requires: V67, Audio
pub unsafe fn Q6_R_clip_RI(rs: i32, const IU5: u32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L11789).
