# Hexagon scalar: polling, awaiting and pausing DMA with `dmpoll`, `dmwait` and `dmpause`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `dmpoll`

```rust
/// `Rd32=dmpoll`
///
/// Instruction Type: ST
/// Execution Slots: SLOT0
/// Requires: V68
pub unsafe fn Q6_R_dmpoll() -> i32;
```

## `dmwait`

```rust
/// `Rd32=dmwait`
///
/// Instruction Type: ST
/// Execution Slots: SLOT0
/// Requires: V68
pub unsafe fn Q6_R_dmwait() -> i32;
```

## `dmpause`

```rust
/// `Rd32=dmpause`
///
/// Instruction Type: ST
/// Execution Slots: SLOT0
/// Requires: V68
pub unsafe fn Q6_R_dmpause() -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L12141).
