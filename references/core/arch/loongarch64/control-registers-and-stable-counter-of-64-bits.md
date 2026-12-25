# LoongArch64 registers: `csrrd`, `csrwr`, `csrxchg`, `iocsrrd_d`, `iocsrwr_d` and `rdtime_d`

LoongArch64 system intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch` unless an entry says otherwise.

## `csrrd`

```rust
/// Reads the CSR
pub unsafe fn csrrd<const IMM14: i32>() -> i64;
```

## `csrwr`

```rust
/// Writes the CSR
pub unsafe fn csrwr<const IMM14: i32>(a: i64) -> i64;
```

## `csrxchg`

```rust
/// Exchanges the CSR
pub unsafe fn csrxchg<const IMM14: i32>(a: i64, b: i64) -> i64;
```

## `iocsrrd_d`

```rust
/// Reads the 64-bit IO-CSR
pub unsafe fn iocsrrd_d(a: i32) -> i64;
```

## `iocsrwr_d`

```rust
/// Writes the 64-bit IO-CSR
pub unsafe fn iocsrwr_d(a: i64, b: i32);
```

## `rdtime_d`

```rust
/// Reads the 64-bit stable counter value and the counter ID
pub fn rdtime_d() -> (i64, isize);
```

Source: [`loongarch64`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/mod.rs#L131).
