# LASX saturating logical shift right and narrow: `lasx_xvssrln` and `lasx_xvssrlni`

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvssrln`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvssrln_bu_h(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvssrln_hu_w(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvssrln_wu_d(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvssrln_b_h(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvssrln_h_w(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvssrln_w_d(a: m256i, b: m256i) -> m256i;
```

## `lasx_xvssrlni`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvssrlni_b_h(a: m256i, b: m256i, const IMM4: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvssrlni_h_w(a: m256i, b: m256i, const IMM5: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvssrlni_w_d(a: m256i, b: m256i, const IMM6: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvssrlni_d_q(a: m256i, b: m256i, const IMM7: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvssrlni_bu_h(a: m256i, b: m256i, const IMM4: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvssrlni_hu_w(a: m256i, b: m256i, const IMM5: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvssrlni_wu_d(a: m256i, b: m256i, const IMM6: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvssrlni_du_q(a: m256i, b: m256i, const IMM7: u32) -> m256i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L1939).
