# RISC-V packed comparisons: `cmpeq16`, `scmplt16`, `ucmplt16`, `scmple16`, `ucmple16` and their 8-bit forms

RISC-V packed SIMD intrinsics, `std::arch::riscv32` and `riscv64`. Nightly-only: `riscv_ext_intrinsics`.

## `cmpeq16`

```rust
/// Compare equality for packed 16-bit elements
pub fn cmpeq16(a: usize, b: usize) -> usize;
```

## `cmpeq8`

```rust
/// Compare equality for packed 8-bit elements
pub fn cmpeq8(a: usize, b: usize) -> usize;
```

## `scmplt16`

```rust
/// Compare whether 16-bit packed signed integers are less than the others
pub fn scmplt16(a: usize, b: usize) -> usize;
```

## `ucmplt16`

```rust
/// Compare whether 16-bit packed unsigned integers are less than the others
pub fn ucmplt16(a: usize, b: usize) -> usize;
```

## `scmplt8`

```rust
/// Compare whether 8-bit packed signed integers are less than the others
pub fn scmplt8(a: usize, b: usize) -> usize;
```

## `ucmplt8`

```rust
/// Compare whether 8-bit packed unsigned integers are less than the others
pub fn ucmplt8(a: usize, b: usize) -> usize;
```

## `scmple16`

```rust
/// Compare whether 16-bit packed signed integers are less than or equal to the others
pub fn scmple16(a: usize, b: usize) -> usize;
```

## `ucmple16`

```rust
/// Compare whether 16-bit packed unsigned integers are less than or equal to the others
pub fn ucmple16(a: usize, b: usize) -> usize;
```

## `scmple8`

```rust
/// Compare whether 8-bit packed signed integers are less than or equal to the others
pub fn scmple8(a: usize, b: usize) -> usize;
```

## `ucmple8`

```rust
/// Compare whether 8-bit packed unsigned integers are less than or equal to the others
pub fn ucmple8(a: usize, b: usize) -> usize;
```

Source: [`p.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/riscv_shared/p.rs#L694).
