# LoongArch registers: `cpucfg`, `rdtimel_w`, `rdtimeh_w`, `movgr2fcsr`, `movfcsr2gr` and the `iocsrrd` and `iocsrwr` forms

LoongArch shared system intrinsics, `std::arch::loongarch32` and `loongarch64`. Nightly-only: `stdarch_loongarch`.

## `cpucfg`

```rust
/// Reads the CPU configuration register
pub fn cpucfg(a: i32) -> i32;
```

## `rdtimel_w`

```rust
/// Reads the lower 32-bit stable counter value and the counter ID
pub fn rdtimel_w() -> (i32, isize);
```

## `rdtimeh_w`

```rust
/// Reads the upper 32-bit stable counter value and the counter ID
pub fn rdtimeh_w() -> (i32, isize);
```

## `movgr2fcsr`

```rust
/// Moves data from a GPR to the FCSR
pub unsafe fn movgr2fcsr<const IMM2: i32>(a: i32);
```

## `movfcsr2gr`

```rust
/// Moves data from a FCSR to the GPR
pub fn movfcsr2gr<const IMM2: i32>() -> i32;
```

## `iocsrrd_b`

```rust
/// Reads the 8-bit IO-CSR
pub unsafe fn iocsrrd_b(a: i32) -> i32;
```

## `iocsrrd_h`

```rust
/// Reads the 16-bit IO-CSR
pub unsafe fn iocsrrd_h(a: i32) -> i32;
```

## `iocsrrd_w`

```rust
/// Reads the 32-bit IO-CSR
pub unsafe fn iocsrrd_w(a: i32) -> i32;
```

## `iocsrwr_b`

```rust
/// Writes the 8-bit IO-CSR
pub unsafe fn iocsrwr_b(a: i32, b: i32);
```

## `iocsrwr_h`

```rust
/// Writes the 16-bit IO-CSR
pub unsafe fn iocsrwr_h(a: i32, b: i32);
```

## `iocsrwr_w`

```rust
/// Writes the 32-bit IO-CSR
pub unsafe fn iocsrwr_w(a: i32, b: i32);
```

Source: [`loongarch_shared`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch_shared/mod.rs#L146).
