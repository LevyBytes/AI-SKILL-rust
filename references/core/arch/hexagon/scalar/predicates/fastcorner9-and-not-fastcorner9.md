# Hexagon scalar: corner detection test with `fastcorner9_pp` and `not_fastcorner9_pp`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `fastcorner9_pp`

```rust
/// `Pd4=fastcorner9(Ps4,Pt4)`
///
/// Instruction Type: CR
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_fastcorner9_pp(ps: i32, pt: i32) -> i32;
```

## `not_fastcorner9_pp`

```rust
/// `Pd4=!fastcorner9(Ps4,Pt4)`
///
/// Instruction Type: CR
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_not_fastcorner9_pp(ps: i32, pt: i32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L4706).
