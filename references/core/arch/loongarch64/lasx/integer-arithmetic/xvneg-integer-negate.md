# LASX integer negate: `lasx_xvneg`

Portable LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvneg`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvneg_b(a: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvneg_h(a: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvneg_w(a: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvneg_d(a: m256i) -> m256i;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/portable.rs#L599).
