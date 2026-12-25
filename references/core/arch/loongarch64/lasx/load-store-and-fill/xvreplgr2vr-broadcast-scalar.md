# LASX broadcast from a general register: `lasx_xvreplgr2vr`

Portable LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvreplgr`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvreplgr2vr_b(a: i32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvreplgr2vr_h(a: i32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvreplgr2vr_w(a: i32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvreplgr2vr_d(a: i64) -> m256i;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/portable.rs#L621).
