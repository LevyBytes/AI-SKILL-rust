# LASX insert of another vector's lowest lane: `lasx_xvinsve0`

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvinsve`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvinsve0_w(a: m256i, b: m256i, const IMM3: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvinsve0_d(a: m256i, b: m256i, const IMM2: u32) -> m256i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L2358).
