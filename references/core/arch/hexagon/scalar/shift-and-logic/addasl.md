# Hexagon scalar: adding a shifted register with `addasl`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `addasl`

```rust
/// `Rd32=addasl(Rt32,Rs32,#u3)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_addasl_RRI(rt: i32, rs: i32, const IU3: u32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L8870).
