# Hexagon scalar: reducing a predicate with `all8_p` and `any8_p`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `all8_p`

```rust
/// `Pd4=all8(Ps4)`
///
/// Instruction Type: CR
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_all8_p(ps: i32) -> i32;
```

## `any8_p`

```rust
/// `Pd4=any8(Ps4)`
///
/// Instruction Type: CR
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_any8_p(ps: i32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L4206).
