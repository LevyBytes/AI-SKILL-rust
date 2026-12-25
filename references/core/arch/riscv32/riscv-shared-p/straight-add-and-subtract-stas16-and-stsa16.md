# RISC-V packed straight addition and subtraction: the `stas16` and `stsa16` families

RISC-V packed SIMD intrinsics, `std::arch::riscv32` and `riscv64`. Nightly-only: `riscv_ext_intrinsics`.

## `stas16`

```rust
/// Straight adds and subtracts packed 16-bit signed numbers, discarding overflow bits
pub fn stas16(a: usize, b: usize) -> usize;
```

## `rstas16`

```rust
/// Straight halves of adds and subtracts packed 16-bit signed numbers, dropping least bits
pub fn rstas16(a: usize, b: usize) -> usize;
```

## `urstas16`

```rust
/// Straight halves of adds and subtracts packed 16-bit unsigned numbers, dropping least bits
pub fn urstas16(a: usize, b: usize) -> usize;
```

## `kstas16`

```rust
/// Straight adds and subtracts packed 16-bit signed numbers, saturating at the numeric bounds
pub fn kstas16(a: usize, b: usize) -> usize;
```

## `ukstas16`

```rust
/// Straight adds and subtracts packed 16-bit unsigned numbers, saturating at the numeric bounds
pub fn ukstas16(a: usize, b: usize) -> usize;
```

## `stsa16`

```rust
/// Straight subtracts and adds packed 16-bit signed numbers, discarding overflow bits
pub fn stsa16(a: usize, b: usize) -> usize;
```

## `rstsa16`

```rust
/// Straight halves of subtracts and adds packed 16-bit signed numbers, dropping least bits
pub fn rstsa16(a: usize, b: usize) -> usize;
```

## `urstsa16`

```rust
/// Straight halves of subtracts and adds packed 16-bit unsigned numbers, dropping least bits
pub fn urstsa16(a: usize, b: usize) -> usize;
```

## `kstsa16`

```rust
/// Straight subtracts and adds packed 16-bit signed numbers, saturating at the numeric bounds
pub fn kstsa16(a: usize, b: usize) -> usize;
```

## `ukstsa16`

```rust
/// Straight subtracts and adds packed 16-bit unsigned numbers, saturating at the numeric bounds
pub fn ukstsa16(a: usize, b: usize) -> usize;
```

Source: [`p.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/riscv_shared/p.rs#L262).
