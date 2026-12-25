# LASX broadcast of the lowest lane: `lasx_xvreplve0`

Portable LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvreplve`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvreplve0_b(a: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvreplve0_h(a: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvreplve0_w(a: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvreplve0_d(a: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvreplve0_q(a: m256i) -> m256i;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/portable.rs#L615).
