# Hexagon scalar: table indexes with `tableidxb`, `tableidxh`, `tableidxw` and `tableidxd`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `tableidxb`

```rust
/// `Rx32=tableidxb(Rs32,#u4,#U5)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_tableidxb_RII(rx: i32, rs: i32, const IU4: u32, const IU5: u32) -> i32;
```

## `tableidxh`

```rust
/// `Rx32=tableidxh(Rs32,#u4,#U5)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_tableidxh_RII(rx: i32, rs: i32, const IU4: u32, const IU5: u32) -> i32;
```

## `tableidxw`

```rust
/// `Rx32=tableidxw(Rs32,#u4,#U5)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_tableidxw_RII(rx: i32, rs: i32, const IU4: u32, const IU5: u32) -> i32;
```

## `tableidxd`

```rust
/// `Rx32=tableidxd(Rs32,#u4,#U5)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_tableidxd_RII(rx: i32, rs: i32, const IU4: u32, const IU5: u32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L10498).
