# LASX integer minimum: `lasx_xvmin` and `lasx_xvmini`

Portable LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvmin`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvmin_b(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvmin_h(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvmin_w(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvmin_d(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvmin_bu(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvmin_hu(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvmin_wu(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvmin_du(a: m256i, b: m256i) -> m256i;
```

## `lasx_xvmini`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvmini_bu(a: m256i, const IMM: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvmini_hu(a: m256i, const IMM: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvmini_wu(a: m256i, const IMM: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvmini_du(a: m256i, const IMM: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvmini_b(a: m256i, const IMM: i32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvmini_h(a: m256i, const IMM: i32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvmini_w(a: m256i, const IMM: i32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvmini_d(a: m256i, const IMM: i32) -> m256i;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/portable.rs#L652).
