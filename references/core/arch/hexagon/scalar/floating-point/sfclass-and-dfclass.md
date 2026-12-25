# Hexagon scalar: classifying values with `sfclass` and `dfclass`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `sfclass`

```rust
/// `Pd4=sfclass(Rs32,#u5)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_sfclass_RI(rs: f32, const IU5: u32) -> i32;
```

## `dfclass`

```rust
/// `Pd4=dfclass(Rss32,#u5)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_dfclass_PI(rss: f64, const IU5: u32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L5184).
