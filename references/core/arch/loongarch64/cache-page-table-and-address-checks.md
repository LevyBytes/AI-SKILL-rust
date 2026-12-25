# LoongArch64 memory management: `cacop`, `lddir`, `ldpte`, `asrtle` and `asrtgt`

LoongArch64 system intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch` unless an entry says otherwise.

## `cacop`

```rust
/// Generates the cache operation instruction
pub unsafe fn cacop<const IMM5: i64, const IMM_S12: i64>(b: i64);
```

## `lddir`

```rust
/// Loads the page table directory entry
pub unsafe fn lddir(a: i64, const IMM8: i64) -> i64;
```

## `ldpte`

```rust
/// Loads the page table entry
pub unsafe fn ldpte(a: i64, const IMM8: i64);
```

## `asrtle`

```rust
/// Generates the less-than-or-equal assertion instruction
pub unsafe fn asrtle(a: i64, b: i64);
```

## `asrtgt`

```rust
/// Generates the greater-than assertion instruction
pub unsafe fn asrtgt(a: i64, b: i64);
```

Source: [`loongarch64`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/mod.rs#L122).
