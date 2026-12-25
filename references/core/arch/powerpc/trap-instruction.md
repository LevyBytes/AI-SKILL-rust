# PowerPC abort: `trap`

PowerPC trap intrinsics, `std::arch::powerpc` and `powerpc64`. Nightly-only: `stdarch_powerpc`.

## `trap`

```rust
/// Generates the trap instruction `TRAP`
pub unsafe fn trap() -> !;
```

Source: [`powerpc`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/powerpc/mod.rs#L20).
