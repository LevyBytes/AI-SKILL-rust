# LASX insert from a general register: `lasx_xvinsgr2vr`

Portable LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvinsgr`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvinsgr2vr_w(a: m256i, b: i32, const IMM: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvinsgr2vr_d(a: m256i, b: i64, const IMM: u32) -> m256i;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/portable.rs#L896).
