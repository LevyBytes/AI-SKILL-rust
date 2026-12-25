# Hexagon scalar: copying a predicate with `Q6_p_equals_p` and `Q6_R_equals_p`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `equals_p`

```rust
/// `Pd4=Ps4`
///
/// Instruction Type: MAPPING
/// Execution Slots: SLOT0123
pub unsafe fn Q6_p_equals_p(ps: i32) -> i32;

/// `Rd32=Ps4`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_equals_p(ps: i32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L4532).
