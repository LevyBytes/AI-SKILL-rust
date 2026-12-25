# LASX integer less-than: `lasx_xvslt` and `lasx_xvslti`

Portable LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvslt`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvslt_b(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvslt_h(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvslt_w(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvslt_d(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvslt_bu(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvslt_hu(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvslt_wu(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvslt_du(a: m256i, b: m256i) -> m256i;
```

## `lasx_xvslti`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvslti_bu(a: m256i, const IMM: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvslti_hu(a: m256i, const IMM: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvslti_wu(a: m256i, const IMM: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvslti_du(a: m256i, const IMM: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvslti_b(a: m256i, const IMM: i32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvslti_h(a: m256i, const IMM: i32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvslti_w(a: m256i, const IMM: i32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvslti_d(a: m256i, const IMM: i32) -> m256i;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/portable.rs#L664).
