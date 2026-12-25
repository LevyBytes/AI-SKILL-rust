# LASX integer add: `lasx_xvadd` and `lasx_xvaddi`

Portable LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvadd`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvadd_b(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvadd_h(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvadd_w(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvadd_d(a: m256i, b: m256i) -> m256i;
```

## `lasx_xvaddi`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvaddi_bu(a: m256i, const IMM: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvaddi_hu(a: m256i, const IMM: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvaddi_wu(a: m256i, const IMM: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvaddi_du(a: m256i, const IMM: u32) -> m256i;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/portable.rs#L636).
