# LASX signaling floating-point comparisons: `lasx_xvfcmp_s*`

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvfcmp`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_saf_d(a: m256d, b: m256d) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_saf_s(a: m256, b: m256) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_seq_d(a: m256d, b: m256d) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_seq_s(a: m256, b: m256) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_sle_d(a: m256d, b: m256d) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_sle_s(a: m256, b: m256) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_slt_d(a: m256d, b: m256d) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_slt_s(a: m256, b: m256) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_sne_d(a: m256d, b: m256d) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_sne_s(a: m256, b: m256) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_sor_d(a: m256d, b: m256d) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_sor_s(a: m256, b: m256) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_sueq_d(a: m256d, b: m256d) -> m256i;
```

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_sueq_s(a: m256, b: m256) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_sule_d(a: m256d, b: m256d) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_sule_s(a: m256, b: m256) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_sult_d(a: m256d, b: m256d) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_sult_s(a: m256, b: m256) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_sun_d(a: m256d, b: m256d) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_sune_d(a: m256d, b: m256d) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_sune_s(a: m256, b: m256) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcmp_sun_s(a: m256, b: m256) -> m256i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L4122).
