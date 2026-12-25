# RISC-V packed left shifts: `sll16`, `ksll16`, `kslra16` and their 8-bit and rounding forms

RISC-V packed SIMD intrinsics, `std::arch::riscv32` and `riscv64`. Nightly-only: `riscv_ext_intrinsics`.

## `sll16`

```rust
/// Logical left shift packed 16-bit elements, discarding overflow bits
pub fn sll16(a: usize, b: u32) -> usize;
```

## `ksll16`

```rust
/// Logical left shift packed 16-bit elements, saturating at the numeric bounds
pub fn ksll16(a: usize, b: u32) -> usize;
```

## `sll8`

```rust
/// Logical left shift packed 8-bit elements, discarding overflow bits
pub fn sll8(a: usize, b: u32) -> usize;
```

## `ksll8`

```rust
/// Logical left shift packed 8-bit elements, saturating at the numeric bounds
pub fn ksll8(a: usize, b: u32) -> usize;
```

## `kslra16`

```rust
/// Logical saturating left then arithmetic right shift packed 16-bit elements
pub fn kslra16(a: usize, b: i32) -> usize;
```

## `kslra16u`

```rust
/// Logical saturating left then arithmetic right shift packed 16-bit elements
pub fn kslra16u(a: usize, b: i32) -> usize;
```

## `kslra8`

```rust
/// Logical saturating left then arithmetic right shift packed 8-bit elements
pub fn kslra8(a: usize, b: i32) -> usize;
```

## `kslra8u`

```rust
/// Logical saturating left then arithmetic right shift packed 8-bit elements
pub fn kslra8u(a: usize, b: i32) -> usize;
```

Source: [`p.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/riscv_shared/p.rs#L550).
