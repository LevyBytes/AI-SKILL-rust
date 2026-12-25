# RISC-V packed cross addition and subtraction: the `cras16` and `crsa16` families

RISC-V packed SIMD intrinsics, `std::arch::riscv32` and `riscv64`. Nightly-only: `riscv_ext_intrinsics`.

## `cras16`

```rust
/// Cross adds and subtracts packed 16-bit signed numbers, discarding overflow bits
pub fn cras16(a: usize, b: usize) -> usize;
```

## `rcras16`

```rust
/// Cross halves of adds and subtracts packed 16-bit signed numbers, dropping least bits
pub fn rcras16(a: usize, b: usize) -> usize;
```

## `urcras16`

```rust
/// Cross halves of adds and subtracts packed 16-bit unsigned numbers, dropping least bits
pub fn urcras16(a: usize, b: usize) -> usize;
```

## `kcras16`

```rust
/// Cross adds and subtracts packed 16-bit signed numbers, saturating at the numeric bounds
pub fn kcras16(a: usize, b: usize) -> usize;
```

## `ukcras16`

```rust
/// Cross adds and subtracts packed 16-bit unsigned numbers, saturating at the numeric bounds
pub fn ukcras16(a: usize, b: usize) -> usize;
```

## `crsa16`

```rust
/// Cross subtracts and adds packed 16-bit signed numbers, discarding overflow bits
pub fn crsa16(a: usize, b: usize) -> usize;
```

## `rcrsa16`

```rust
/// Cross halves of subtracts and adds packed 16-bit signed numbers, dropping least bits
pub fn rcrsa16(a: usize, b: usize) -> usize;
```

## `urcrsa16`

```rust
/// Cross halves of subtracts and adds packed 16-bit unsigned numbers, dropping least bits
pub fn urcrsa16(a: usize, b: usize) -> usize;
```

## `kcrsa16`

```rust
/// Cross subtracts and adds packed 16-bit signed numbers, saturating at the numeric bounds
pub fn kcrsa16(a: usize, b: usize) -> usize;
```

## `ukcrsa16`

```rust
/// Cross subtracts and adds packed 16-bit unsigned numbers, saturating at the numeric bounds
pub fn ukcrsa16(a: usize, b: usize) -> usize;
```

Source: [`p.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/riscv_shared/p.rs#L142).
