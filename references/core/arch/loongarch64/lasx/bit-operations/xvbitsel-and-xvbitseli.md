# LASX bit select: `lasx_xvbitsel_v` and `lasx_xvbitseli_b`

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvbitsel`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvbitsel_v(a: m256i, b: m256i, c: m256i) -> m256i;
```

## `lasx_xvbitseli`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvbitseli_b(a: m256i, b: m256i, const IMM8: u32) -> m256i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L1405).
