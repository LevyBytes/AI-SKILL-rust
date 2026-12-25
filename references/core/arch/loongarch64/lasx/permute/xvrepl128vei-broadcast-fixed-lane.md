# LASX broadcast of a fixed lane within 128 bits: `lasx_xvrepl128vei`

Portable LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvrepl`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvrepl128vei_b(a: m256i, const IMM: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvrepl128vei_h(a: m256i, const IMM: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvrepl128vei_w(a: m256i, const IMM: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvrepl128vei_d(a: m256i, const IMM: u32) -> m256i;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/portable.rs#L843).
