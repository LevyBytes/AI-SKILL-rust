# Hexagon scalar: packed sign and zero extension with `vsxtbh`, `vsxthw`, `vzxtbh` and `vzxthw`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vsxtbh`

```rust
/// `Rdd32=vsxtbh(Rs32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vsxtbh_R(rs: i32) -> i64;
```

## `vsxthw`

```rust
/// `Rdd32=vsxthw(Rs32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vsxthw_R(rs: i32) -> i64;
```

## `vzxtbh`

```rust
/// `Rdd32=vzxtbh(Rs32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vzxtbh_R(rs: i32) -> i64;
```

## `vzxthw`

```rust
/// `Rdd32=vzxthw(Rs32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vzxthw_R(rs: i32) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L10814).
