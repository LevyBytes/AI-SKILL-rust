# Hexagon scalar: reducing sums of halfwords with `vraddh` and `vradduh`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vraddh`

```rust
/// `Rd32=vraddh(Rss32,Rtt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_vraddh_PP(rss: i64, rtt: i64) -> i32;
```

## `vradduh`

```rust
/// `Rd32=vradduh(Rss32,Rtt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_vradduh_PP(rss: i64, rtt: i64) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L8189).
