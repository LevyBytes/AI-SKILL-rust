# Hexagon scalar: logic on three predicates, AND first, with `and_and_ppp`, `and_and_ppnp`, `and_or_ppp` and `and_or_ppnp`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `and_and_ppp`

```rust
/// `Pd4=and(Ps4,and(Pt4,Pu4))`
///
/// Instruction Type: CR
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_and_and_ppp(ps: i32, pt: i32, pu: i32) -> i32;
```

## `and_and_ppnp`

```rust
/// `Pd4=and(Ps4,and(Pt4,!Pu4))`
///
/// Instruction Type: CR
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_and_and_ppnp(ps: i32, pt: i32, pu: i32) -> i32;
```

## `and_or_ppp`

```rust
/// `Pd4=and(Ps4,or(Pt4,Pu4))`
///
/// Instruction Type: CR
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_and_or_ppp(ps: i32, pt: i32, pu: i32) -> i32;
```

## `and_or_ppnp`

```rust
/// `Pd4=and(Ps4,or(Pt4,!Pu4))`
///
/// Instruction Type: CR
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_and_or_ppnp(ps: i32, pt: i32, pu: i32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L4596).
