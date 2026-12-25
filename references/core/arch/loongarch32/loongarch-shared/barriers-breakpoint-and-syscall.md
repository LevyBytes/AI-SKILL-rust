# LoongArch barriers and traps: `dbar`, `ibar`, `brk` and `syscall`

LoongArch shared system intrinsics, `std::arch::loongarch32` and `loongarch64`. Nightly-only: `stdarch_loongarch`.

## `dbar`

```rust
/// Generates the memory barrier instruction
pub fn dbar<const IMM15: i32>();
```

## `ibar`

```rust
/// Generates the instruction-fetch barrier instruction
pub fn ibar<const IMM15: i32>();
```

## `brk`

```rust
/// Generates the breakpoint instruction
pub unsafe fn brk<const IMM15: i32>();
```

## `syscall`

```rust
/// Generates the syscall instruction
pub unsafe fn syscall<const IMM15: i32>();
```

Source: [`loongarch_shared`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch_shared/mod.rs#L64).
