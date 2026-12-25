# RISC-V packed minimum, maximum and absolute value: `smin16`, `umin16`, `smax16`, `umax16`, `kabs16` and their 8-bit forms

RISC-V packed SIMD intrinsics, `std::arch::riscv32` and `riscv64`. Nightly-only: `riscv_ext_intrinsics`.

## `smin16`

```rust
/// Get minimum values from 16-bit packed signed integers
pub fn smin16(a: usize, b: usize) -> usize;
```

## `umin16`

```rust
/// Get minimum values from 16-bit packed unsigned integers
pub fn umin16(a: usize, b: usize) -> usize;
```

## `smin8`

```rust
/// Get minimum values from 8-bit packed signed integers
pub fn smin8(a: usize, b: usize) -> usize;
```

## `umin8`

```rust
/// Get minimum values from 8-bit packed unsigned integers
pub fn umin8(a: usize, b: usize) -> usize;
```

## `smax16`

```rust
/// Get maximum values from 16-bit packed signed integers
pub fn smax16(a: usize, b: usize) -> usize;
```

## `umax16`

```rust
/// Get maximum values from 16-bit packed unsigned integers
pub fn umax16(a: usize, b: usize) -> usize;
```

## `smax8`

```rust
/// Get maximum values from 8-bit packed signed integers
pub fn smax8(a: usize, b: usize) -> usize;
```

## `umax8`

```rust
/// Get maximum values from 8-bit packed unsigned integers
pub fn umax8(a: usize, b: usize) -> usize;
```

## `kabs16`

```rust
/// Compute the absolute value of packed 16-bit signed integers
pub fn kabs16(a: usize) -> usize;
```

## `kabs8`

```rust
/// Compute the absolute value of packed 8-bit signed integers
pub fn kabs8(a: usize) -> usize;
```

Source: [`p.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/riscv_shared/p.rs#L814).
