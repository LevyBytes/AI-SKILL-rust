# Hexagon scalar: double-precision comparisons with `dfcmp_eq`, `dfcmp_gt`, `dfcmp_ge` and `dfcmp_uo`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `dfcmp_eq`

```rust
/// `Pd4=dfcmp.eq(Rss32,Rtt32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_dfcmp_eq_PP(rss: f64, rtt: f64) -> i32;
```

## `dfcmp_gt`

```rust
/// `Pd4=dfcmp.gt(Rss32,Rtt32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_dfcmp_gt_PP(rss: f64, rtt: f64) -> i32;
```

## `dfcmp_ge`

```rust
/// `Pd4=dfcmp.ge(Rss32,Rtt32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_dfcmp_ge_PP(rss: f64, rtt: f64) -> i32;
```

## `dfcmp_uo`

```rust
/// `Pd4=dfcmp.uo(Rss32,Rtt32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_dfcmp_uo_PP(rss: f64, rtt: f64) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L5102).
