# LASX saturating and rounding logical shift right and narrow: `lasx_xvssrlrn` and `lasx_xvssrlrni`

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvssrlrn`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvssrlrn_bu_h(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvssrlrn_hu_w(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvssrlrn_wu_d(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvssrlrn_b_h(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvssrlrn_h_w(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvssrlrn_w_d(a: m256i, b: m256i) -> m256i;
```

## `lasx_xvssrlrni`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvssrlrni_b_h(a: m256i, b: m256i, const IMM4: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvssrlrni_h_w(a: m256i, b: m256i, const IMM5: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvssrlrni_w_d(a: m256i, b: m256i, const IMM6: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvssrlrni_d_q(a: m256i, b: m256i, const IMM7: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvssrlrni_bu_h(a: m256i, b: m256i, const IMM4: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvssrlrni_hu_w(a: m256i, b: m256i, const IMM5: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvssrlrni_wu_d(a: m256i, b: m256i, const IMM6: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvssrlrni_du_q(a: m256i, b: m256i, const IMM7: u32) -> m256i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L1981).
