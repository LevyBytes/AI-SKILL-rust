# LASX integer less-than-or-equal: `lasx_xvsle` and `lasx_xvslei`

Portable LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvsle`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvsle_b(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsle_h(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsle_w(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsle_d(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsle_bu(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsle_hu(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsle_wu(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsle_du(a: m256i, b: m256i) -> m256i;
```

## `lasx_xvslei`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvslei_bu(a: m256i, const IMM: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvslei_hu(a: m256i, const IMM: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvslei_wu(a: m256i, const IMM: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvslei_du(a: m256i, const IMM: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvslei_b(a: m256i, const IMM: i32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvslei_h(a: m256i, const IMM: i32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvslei_w(a: m256i, const IMM: i32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvslei_d(a: m256i, const IMM: i32) -> m256i;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/portable.rs#L672).
