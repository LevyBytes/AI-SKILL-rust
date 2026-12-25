# LASX extract to a general register: `lasx_xvpickve2gr`

Portable LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvpickve`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvpickve2gr_w(a: m256i, const IMM: u32) -> i32;

#[target_feature(enable = "lasx")]
pub fn lasx_xvpickve2gr_d(a: m256i, const IMM: u32) -> i64;

#[target_feature(enable = "lasx")]
pub fn lasx_xvpickve2gr_wu(a: m256i, const IMM: u32) -> u32;

#[target_feature(enable = "lasx")]
pub fn lasx_xvpickve2gr_du(a: m256i, const IMM: u32) -> u64;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/portable.rs#L853).
