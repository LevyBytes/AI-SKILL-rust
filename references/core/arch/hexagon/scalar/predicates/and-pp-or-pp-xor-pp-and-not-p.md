# Hexagon scalar: logic on two predicates with `and_pp`, `and_pnp`, `or_pp`, `or_pnp`, `xor_pp` and `not_p`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `and_pp`

```rust
/// `Pd4=and(Pt4,Ps4)`
///
/// Instruction Type: CR
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_and_pp(pt: i32, ps: i32) -> i32;
```

## `and_pnp`

```rust
/// `Pd4=and(Pt4,!Ps4)`
///
/// Instruction Type: CR
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_and_pnp(pt: i32, ps: i32) -> i32;
```

## `or_pp`

```rust
/// `Pd4=or(Pt4,Ps4)`
///
/// Instruction Type: CR
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_or_pp(pt: i32, ps: i32) -> i32;
```

## `or_pnp`

```rust
/// `Pd4=or(Pt4,!Ps4)`
///
/// Instruction Type: CR
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_or_pnp(pt: i32, ps: i32) -> i32;
```

## `xor_pp`

```rust
/// `Pd4=xor(Ps4,Pt4)`
///
/// Instruction Type: CR
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_xor_pp(ps: i32, pt: i32) -> i32;
```

## `not_p`

```rust
/// `Pd4=not(Ps4)`
///
/// Instruction Type: CR
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_not_p(ps: i32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L4217).
