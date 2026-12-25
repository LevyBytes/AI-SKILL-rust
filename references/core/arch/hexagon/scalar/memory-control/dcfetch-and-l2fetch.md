# Hexagon scalar: prefetching with `Q6_dcfetch_A`, `Q6_l2fetch_AR` and `Q6_l2fetch_AP`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `Q6_dcfetch_A`

```rust
/// `dcfetch(Rs32)`
///
/// Instruction Type: MAPPING
/// Execution Slots: SLOT0123
pub unsafe fn Q6_dcfetch_A(rs: i32);
```

## `Q6_l2fetch_AR`

```rust
/// `l2fetch(Rs32,Rt32)`
///
/// Instruction Type: ST
/// Execution Slots: SLOT0
pub unsafe fn Q6_l2fetch_AR(rs: i32, rt: i32);
```

## `Q6_l2fetch_AP`

```rust
/// `l2fetch(Rs32,Rtt32)`
///
/// Instruction Type: ST
/// Execution Slots: SLOT0
pub unsafe fn Q6_l2fetch_AP(rs: i32, rtt: i64);
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L11376).
