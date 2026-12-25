# LASX population count: `lasx_xvpcnt`

Portable LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvpcnt`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvpcnt_b(a: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvpcnt_h(a: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvpcnt_w(a: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvpcnt_d(a: m256i) -> m256i;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/portable.rs#L591).
