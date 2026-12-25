# RISC-V idling a hart: `pause`, `nop` and `wfi`

RISC-V privileged, hint and hypervisor intrinsics, `std::arch::riscv32` and `riscv64`. Nightly-only: `riscv_ext_intrinsics`.

## `pause`

```rust
/// Generates the `PAUSE` instruction
///
/// The PAUSE instruction is a HINT that indicates the current hart's rate of instruction retirement
/// should be temporarily reduced or paused. The duration of its effect must be bounded and may be zero.
pub fn pause();
```

## `nop`

```rust
/// Generates the `NOP` instruction
///
/// The NOP instruction does not change any architecturally visible state, except for
/// advancing the `pc` and incrementing any applicable performance counters.
pub fn nop();
```

## `wfi`

```rust
/// Generates the `WFI` instruction
///
/// The WFI instruction provides a hint to the implementation that the current hart can be stalled
/// until an interrupt might need servicing. This instruction is a hint,
/// and a legal implementation is to simply implement WFI as a NOP.
pub unsafe fn wfi();
```

Source: [`riscv_shared`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/riscv_shared/mod.rs#L46).
