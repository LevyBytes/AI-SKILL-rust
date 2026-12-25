# Hexagon scalar: immediate ANDed or ORed with a shifted register by `and_asl`, `and_lsr`, `or_asl` and `or_lsr`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `and_asl`

```rust
/// `Rx32=and(#u8,asl(Rx32,#U5))`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_and_asl_IRI(const IU8: u32, rx: i32, const IU5: u32) -> i32;
```

## `and_lsr`

```rust
/// `Rx32=and(#u8,lsr(Rx32,#U5))`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_and_lsr_IRI(const IU8: u32, rx: i32, const IU5: u32) -> i32;
```

## `or_asl`

```rust
/// `Rx32=or(#u8,asl(Rx32,#U5))`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_or_asl_IRI(const IU8: u32, rx: i32, const IU5: u32) -> i32;
```

## `or_lsr`

```rust
/// `Rx32=or(#u8,lsr(Rx32,#U5))`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_or_lsr_IRI(const IU8: u32, rx: i32, const IU5: u32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L10944).
