# RISC-V packed sums over bytes: `pbsad`, `pbsada`, `smaqa`, `umaqa` and `smaqasu`

RISC-V packed SIMD intrinsics, `std::arch::riscv32` and `riscv64`. Nightly-only: `riscv_ext_intrinsics`.

## `pbsad`

```rust
/// Calculate the sum of absolute difference of unsigned 8-bit data elements
pub fn pbsad(a: usize, b: usize) -> usize;
```

## `pbsada`

```rust
/// Calculate and accumulate the sum of absolute difference of unsigned 8-bit data elements
pub fn pbsada(t: usize, a: usize, b: usize) -> usize;
```

## `smaqa`

```rust
/// Multiply signed 8-bit elements and add 16-bit elements on results for packed 32-bit chunks
pub fn smaqa(t: usize, a: usize, b: usize) -> usize;
```

## `umaqa`

```rust
/// Multiply unsigned 8-bit elements and add 16-bit elements on results for packed 32-bit chunks
pub fn umaqa(t: usize, a: usize, b: usize) -> usize;
```

## `smaqasu`

```rust
/// Multiply signed to unsigned 8-bit and add 16-bit elements on results for packed 32-bit chunks
pub fn smaqasu(t: usize, a: usize, b: usize) -> usize;
```

Source: [`p.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/riscv_shared/p.rs#L1181).
