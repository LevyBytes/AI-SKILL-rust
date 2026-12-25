# LASX broadcast of a lane chosen at run time: `lasx_xvreplve`

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvreplve`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvreplve_b(a: m256i, b: i32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvreplve_h(a: m256i, b: i32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvreplve_w(a: m256i, b: i32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvreplve_d(a: m256i, b: i32) -> m256i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L1701).
