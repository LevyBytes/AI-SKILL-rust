# LASX integer maximum: `lasx_xvmax` and `lasx_xvmaxi`

Portable LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvmax`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvmax_b(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvmax_h(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvmax_w(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvmax_d(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvmax_bu(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvmax_hu(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvmax_wu(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvmax_du(a: m256i, b: m256i) -> m256i;
```

## `lasx_xvmaxi`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvmaxi_bu(a: m256i, const IMM: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvmaxi_hu(a: m256i, const IMM: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvmaxi_wu(a: m256i, const IMM: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvmaxi_du(a: m256i, const IMM: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvmaxi_b(a: m256i, const IMM: i32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvmaxi_h(a: m256i, const IMM: i32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvmaxi_w(a: m256i, const IMM: i32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvmaxi_d(a: m256i, const IMM: i32) -> m256i;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/portable.rs#L644).
