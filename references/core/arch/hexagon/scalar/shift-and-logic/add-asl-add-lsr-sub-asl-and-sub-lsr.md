# Hexagon scalar: immediate plus or minus a shifted register with `add_asl`, `add_lsr`, `sub_asl` and `sub_lsr`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `add_asl`

```rust
/// `Rx32=add(#u8,asl(Rx32,#U5))`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_add_asl_IRI(const IU8: u32, rx: i32, const IU5: u32) -> i32;
```

## `add_lsr`

```rust
/// `Rx32=add(#u8,lsr(Rx32,#U5))`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_add_lsr_IRI(const IU8: u32, rx: i32, const IU5: u32) -> i32;
```

## `sub_asl`

```rust
/// `Rx32=sub(#u8,asl(Rx32,#U5))`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_sub_asl_IRI(const IU8: u32, rx: i32, const IU5: u32) -> i32;
```

## `sub_lsr`

```rust
/// `Rx32=sub(#u8,lsr(Rx32,#U5))`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_sub_lsr_IRI(const IU8: u32, rx: i32, const IU5: u32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L10916).
