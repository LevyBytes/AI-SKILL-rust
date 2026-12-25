# RISC-V packed right shifts: `sra16`, `sra8`, `srl16`, `srl8` and their rounding forms

RISC-V packed SIMD intrinsics, `std::arch::riscv32` and `riscv64`. Nightly-only: `riscv_ext_intrinsics`.

## `sra16`

```rust
/// Arithmetic right shift packed 16-bit elements without rounding up
pub fn sra16(a: usize, b: u32) -> usize;
```

## `sra16u`

```rust
/// Arithmetic right shift packed 16-bit elements with rounding up
pub fn sra16u(a: usize, b: u32) -> usize;
```

## `sra8`

```rust
/// Arithmetic right shift packed 8-bit elements without rounding up
pub fn sra8(a: usize, b: u32) -> usize;
```

## `sra8u`

```rust
/// Arithmetic right shift packed 8-bit elements with rounding up
pub fn sra8u(a: usize, b: u32) -> usize;
```

## `srl16`

```rust
/// Logical right shift packed 16-bit elements without rounding up
pub fn srl16(a: usize, b: u32) -> usize;
```

## `srl16u`

```rust
/// Logical right shift packed 16-bit elements with rounding up
pub fn srl16u(a: usize, b: u32) -> usize;
```

## `srl8`

```rust
/// Logical right shift packed 8-bit elements without rounding up
pub fn srl8(a: usize, b: u32) -> usize;
```

## `srl8u`

```rust
/// Logical right shift packed 8-bit elements with rounding up
pub fn srl8u(a: usize, b: u32) -> usize;
```

Source: [`p.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/riscv_shared/p.rs#L502).
