# LASX permute: `lasx_xvperm_w` and `lasx_xvpermi`

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvperm`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvperm_w(a: m256i, b: m256i) -> m256i;
```

## `lasx_xvpermi`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvpermi_w(a: m256i, b: m256i, const IMM8: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvpermi_q(a: m256i, b: m256i, const IMM8: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvpermi_d(a: m256i, const IMM8: u32) -> m256i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L2544).
