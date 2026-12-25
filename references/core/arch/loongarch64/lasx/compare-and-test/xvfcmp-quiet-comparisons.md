# LASX quiet floating-point comparisons: `lasx_xvfcmp_c*`

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvfcmp`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_caf_d(a: m256d, b: m256d) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_caf_s(a: m256, b: m256) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_ceq_d(a: m256d, b: m256d) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_ceq_s(a: m256, b: m256) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_cle_d(a: m256d, b: m256d) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_cle_s(a: m256, b: m256) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_clt_d(a: m256d, b: m256d) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_clt_s(a: m256, b: m256) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_cne_d(a: m256d, b: m256d) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_cne_s(a: m256, b: m256) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_cor_d(a: m256d, b: m256d) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_cor_s(a: m256, b: m256) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_cueq_d(a: m256d, b: m256d) -> m256i;
```

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_cueq_s(a: m256, b: m256) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_cule_d(a: m256d, b: m256d) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_cule_s(a: m256, b: m256) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_cult_d(a: m256d, b: m256d) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_cult_s(a: m256, b: m256) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_cun_d(a: m256d, b: m256d) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_cune_d(a: m256d, b: m256d) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_cune_s(a: m256, b: m256) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_cun_s(a: m256, b: m256) -> m256i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L3968).
