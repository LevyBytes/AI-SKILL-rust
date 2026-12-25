# LASX saturating arithmetic shift right and narrow: `lasx_xvssran` and `lasx_xvssrani`

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvssran`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvssran_b_h(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvssran_h_w(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvssran_w_d(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvssran_bu_h(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvssran_hu_w(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvssran_wu_d(a: m256i, b: m256i) -> m256i;
```

## `lasx_xvssrani`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvssrani_b_h(a: m256i, b: m256i, const IMM4: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvssrani_h_w(a: m256i, b: m256i, const IMM5: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvssrani_w_d(a: m256i, b: m256i, const IMM6: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvssrani_d_q(a: m256i, b: m256i, const IMM7: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvssrani_bu_h(a: m256i, b: m256i, const IMM4: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvssrani_hu_w(a: m256i, b: m256i, const IMM5: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvssrani_wu_d(a: m256i, b: m256i, const IMM6: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvssrani_du_q(a: m256i, b: m256i, const IMM7: u32) -> m256i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L1813).
