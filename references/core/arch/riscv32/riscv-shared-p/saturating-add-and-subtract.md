# RISC-V packed saturating arithmetic: `kadd16`, `ukadd16`, `ksub16`, `uksub16`, their 8-bit forms and `kaddh`, `ksubh`, `ukaddh` and `uksubh`

RISC-V packed SIMD intrinsics, `std::arch::riscv32` and `riscv64`. Nightly-only: `riscv_ext_intrinsics`.

## `kadd16`

```rust
/// Adds packed 16-bit signed numbers, saturating at the numeric bounds
pub fn kadd16(a: usize, b: usize) -> usize;
```

## `ukadd16`

```rust
/// Adds packed 16-bit unsigned numbers, saturating at the numeric bounds
pub fn ukadd16(a: usize, b: usize) -> usize;
```

## `kadd8`

```rust
/// Adds packed 8-bit signed numbers, saturating at the numeric bounds
pub fn kadd8(a: usize, b: usize) -> usize;
```

## `ukadd8`

```rust
/// Adds packed 8-bit unsigned numbers, saturating at the numeric bounds
pub fn ukadd8(a: usize, b: usize) -> usize;
```

## `ksub16`

```rust
/// Subtracts packed 16-bit signed numbers, saturating at the numeric bounds
pub fn ksub16(a: usize, b: usize) -> usize;
```

## `uksub16`

```rust
/// Subtracts packed 16-bit unsigned numbers, saturating at the numeric bounds
pub fn uksub16(a: usize, b: usize) -> usize;
```

## `ksub8`

```rust
/// Subtracts packed 8-bit signed numbers, saturating at the numeric bounds
pub fn ksub8(a: usize, b: usize) -> usize;
```

## `uksub8`

```rust
/// Subtracts packed 8-bit unsigned numbers, saturating at the numeric bounds
pub fn uksub8(a: usize, b: usize) -> usize;
```

## `kaddh`

```rust
/// Adds signed lower 16-bit content of two registers with Q15 saturation
pub fn kaddh(a: usize, b: usize) -> usize;
```

## `ksubh`

```rust
/// Subtracts signed lower 16-bit content of two registers with Q15 saturation
pub fn ksubh(a: usize, b: usize) -> usize;
```

## `ukaddh`

```rust
/// Adds signed lower 16-bit content of two registers with U16 saturation
pub fn ukaddh(a: usize, b: usize) -> usize;
```

## `uksubh`

```rust
/// Subtracts signed lower 16-bit content of two registers with U16 saturation
pub fn uksubh(a: usize, b: usize) -> usize;
```

Source: [`p.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/riscv_shared/p.rs#L58).
