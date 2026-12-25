# LSX extract to a general register: `lsx_vpickve2gr`

Portable LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vpickve`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vpickve2gr_b(a: m128i, const IMM: u32) -> i32;

#[target_feature(enable = "lsx")]
pub fn lsx_vpickve2gr_h(a: m128i, const IMM: u32) -> i32;

#[target_feature(enable = "lsx")]
pub fn lsx_vpickve2gr_w(a: m128i, const IMM: u32) -> i32;

#[target_feature(enable = "lsx")]
pub fn lsx_vpickve2gr_d(a: m128i, const IMM: u32) -> i64;

#[target_feature(enable = "lsx")]
pub fn lsx_vpickve2gr_bu(a: m128i, const IMM: u32) -> u32;

#[target_feature(enable = "lsx")]
pub fn lsx_vpickve2gr_hu(a: m128i, const IMM: u32) -> u32;

#[target_feature(enable = "lsx")]
pub fn lsx_vpickve2gr_wu(a: m128i, const IMM: u32) -> u32;

#[target_feature(enable = "lsx")]
pub fn lsx_vpickve2gr_du(a: m128i, const IMM: u32) -> u64;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/portable.rs#L523).
