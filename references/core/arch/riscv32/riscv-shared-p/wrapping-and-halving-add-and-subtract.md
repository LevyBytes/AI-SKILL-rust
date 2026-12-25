# RISC-V packed wrapping and halving arithmetic: `add16`, `sub16`, `radd16`, `ursub16` and their 8-bit forms

RISC-V packed SIMD intrinsics, `std::arch::riscv32` and `riscv64`. Nightly-only: `riscv_ext_intrinsics`.

## `add16`

```rust
/// Adds packed 16-bit signed numbers, discarding overflow bits
pub fn add16(a: usize, b: usize) -> usize;
```

## `add8`

```rust
/// Adds packed 8-bit signed numbers, discarding overflow bits
pub fn add8(a: usize, b: usize) -> usize;
```

## `sub16`

```rust
/// Subtracts packed 16-bit signed numbers, discarding overflow bits
pub fn sub16(a: usize, b: usize) -> usize;
```

## `sub8`

```rust
/// Subtracts packed 8-bit signed numbers, discarding overflow bits
pub fn sub8(a: usize, b: usize) -> usize;
```

## `radd16`

```rust
/// Halves the sum of packed 16-bit signed numbers, dropping least bits
pub fn radd16(a: usize, b: usize) -> usize;
```

## `uradd16`

```rust
/// Halves the sum of packed 16-bit unsigned numbers, dropping least bits
pub fn uradd16(a: usize, b: usize) -> usize;
```

## `radd8`

```rust
/// Halves the sum of packed 8-bit signed numbers, dropping least bits
pub fn radd8(a: usize, b: usize) -> usize;
```

## `uradd8`

```rust
/// Halves the sum of packed 8-bit unsigned numbers, dropping least bits
pub fn uradd8(a: usize, b: usize) -> usize;
```

## `rsub16`

```rust
/// Halves the subtraction result of packed 16-bit signed numbers, dropping least bits
pub fn rsub16(a: usize, b: usize) -> usize;
```

## `ursub16`

```rust
/// Halves the subtraction result of packed 16-bit unsigned numbers, dropping least bits
pub fn ursub16(a: usize, b: usize) -> usize;
```

## `rsub8`

```rust
/// Halves the subtraction result of packed 8-bit signed numbers, dropping least bits
pub fn rsub8(a: usize, b: usize) -> usize;
```

## `ursub8`

```rust
/// Halves the subtraction result of packed 8-bit unsigned numbers, dropping least bits
pub fn ursub8(a: usize, b: usize) -> usize;
```

Source: [`p.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/riscv_shared/p.rs#L22).
