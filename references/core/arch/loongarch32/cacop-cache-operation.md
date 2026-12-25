# LoongArch32 cache maintenance: `cacop`

LoongArch32 system intrinsics, `std::arch::loongarch32`. Nightly-only: `stdarch_loongarch`.

## `cacop`

```rust
/// Generates the cache operation instruction
pub unsafe fn cacop<const IMM5: i32, const IMM_S12: i32>(b: i32);
```

Source: [`loongarch32`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch32/mod.rs#L20).
