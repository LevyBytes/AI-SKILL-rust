# LoongArch32 control and status registers: `csrrd`, `csrwr` and `csrxchg`

LoongArch32 system intrinsics, `std::arch::loongarch32`. Nightly-only: `stdarch_loongarch`.

## `csrrd`

```rust
/// Reads the CSR
pub unsafe fn csrrd<const IMM14: i32>() -> i32;
```

## `csrwr`

```rust
/// Writes the CSR
pub unsafe fn csrwr<const IMM14: i32>(a: i32) -> i32;
```

## `csrxchg`

```rust
/// Exchanges the CSR
pub unsafe fn csrxchg<const IMM14: i32>(a: i32, b: i32) -> i32;
```

Source: [`loongarch32`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch32/mod.rs#L29).
