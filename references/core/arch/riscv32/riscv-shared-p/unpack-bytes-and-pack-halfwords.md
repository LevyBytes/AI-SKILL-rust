# RISC-V packed unpacking and packing: the `sunpkd8` and `zunpkd8` families, `pkbt16` and `pktb16`

RISC-V packed SIMD intrinsics, `std::arch::riscv32` and `riscv64`. Nightly-only: `riscv_ext_intrinsics`.

## `sunpkd810`

```rust
/// Unpack first and zeroth into two 16-bit signed halfwords in each 32-bit chunk
pub fn sunpkd810(a: usize) -> usize;
```

## `sunpkd820`

```rust
/// Unpack second and zeroth into two 16-bit signed halfwords in each 32-bit chunk
pub fn sunpkd820(a: usize) -> usize;
```

## `sunpkd830`

```rust
/// Unpack third and zeroth into two 16-bit signed halfwords in each 32-bit chunk
pub fn sunpkd830(a: usize) -> usize;
```

## `sunpkd831`

```rust
/// Unpack third and first into two 16-bit signed halfwords in each 32-bit chunk
pub fn sunpkd831(a: usize) -> usize;
```

## `sunpkd832`

```rust
/// Unpack third and second into two 16-bit signed halfwords in each 32-bit chunk
pub fn sunpkd832(a: usize) -> usize;
```

## `zunpkd810`

```rust
/// Unpack first and zeroth into two 16-bit unsigned halfwords in each 32-bit chunk
pub fn zunpkd810(a: usize) -> usize;
```

## `zunpkd820`

```rust
/// Unpack second and zeroth into two 16-bit unsigned halfwords in each 32-bit chunk
pub fn zunpkd820(a: usize) -> usize;
```

## `zunpkd830`

```rust
/// Unpack third and zeroth into two 16-bit unsigned halfwords in each 32-bit chunk
pub fn zunpkd830(a: usize) -> usize;
```

## `zunpkd831`

```rust
/// Unpack third and first into two 16-bit unsigned halfwords in each 32-bit chunk
pub fn zunpkd831(a: usize) -> usize;
```

## `zunpkd832`

```rust
/// Unpack third and second into two 16-bit unsigned halfwords in each 32-bit chunk
pub fn zunpkd832(a: usize) -> usize;
```

## `pkbt16`

```rust
/// Pack two 16-bit data from bottom and top half from 32-bit chunks
pub fn pkbt16(a: usize, b: usize) -> usize;
```

## `pktb16`

```rust
/// Pack two 16-bit data from top and bottom half from 32-bit chunks
pub fn pktb16(a: usize, b: usize) -> usize;
```

Source: [`p.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/riscv_shared/p.rs#L1011).
