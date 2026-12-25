# RISC-V packed bit counts and swaps: `clrs32`, `clrs16`, `clrs8`, `clz32`, `clz16`, `clz8`, `swap16` and `swap8`

RISC-V packed SIMD intrinsics, `std::arch::riscv32` and `riscv64`. Nightly-only: `riscv_ext_intrinsics`.

## `clrs32`

```rust
/// Count the number of redundant sign bits of the packed 32-bit elements
pub fn clrs32(a: usize) -> usize;
```

## `clrs16`

```rust
/// Count the number of redundant sign bits of the packed 16-bit elements
pub fn clrs16(a: usize) -> usize;
```

## `clrs8`

```rust
/// Count the number of redundant sign bits of the packed 8-bit elements
pub fn clrs8(a: usize) -> usize;
```

## `clz32`

```rust
/// Count the number of leading zero bits of the packed 32-bit elements
pub fn clz32(a: usize) -> usize;
```

## `clz16`

```rust
/// Count the number of leading zero bits of the packed 16-bit elements
pub fn clz16(a: usize) -> usize;
```

## `clz8`

```rust
/// Count the number of leading zero bits of the packed 8-bit elements
pub fn clz8(a: usize) -> usize;
```

## `swap16`

```rust
/// Swap the 16-bit halfwords within each 32-bit word of a register
pub fn swap16(a: usize) -> usize;
```

## `swap8`

```rust
/// Swap the 8-bit bytes within each 16-bit halfword of a register.
pub fn swap8(a: usize) -> usize;
```

Source: [`p.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/riscv_shared/p.rs#L1157).
