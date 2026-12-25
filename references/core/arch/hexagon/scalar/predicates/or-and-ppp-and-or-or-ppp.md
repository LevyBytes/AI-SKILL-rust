# Hexagon scalar: logic on three predicates, OR first, with `or_and_ppp`, `or_and_ppnp`, `or_or_ppp` and `or_or_ppnp`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `or_and_ppp`

```rust
/// `Pd4=or(Ps4,and(Pt4,Pu4))`
///
/// Instruction Type: CR
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_or_and_ppp(ps: i32, pt: i32, pu: i32) -> i32;
```

## `or_and_ppnp`

```rust
/// `Pd4=or(Ps4,and(Pt4,!Pu4))`
///
/// Instruction Type: CR
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_or_and_ppnp(ps: i32, pt: i32, pu: i32) -> i32;
```

## `or_or_ppp`

```rust
/// `Pd4=or(Ps4,or(Pt4,Pu4))`
///
/// Instruction Type: CR
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_or_or_ppp(ps: i32, pt: i32, pu: i32) -> i32;
```

## `or_or_ppnp`

```rust
/// `Pd4=or(Ps4,or(Pt4,!Pu4))`
///
/// Instruction Type: CR
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_or_or_ppnp(ps: i32, pt: i32, pu: i32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L4759).
