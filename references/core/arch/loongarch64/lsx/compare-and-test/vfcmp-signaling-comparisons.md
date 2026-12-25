# LSX signaling floating-point comparisons: `lsx_vfcmp_s*`

LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vfcmp`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_saf_d(a: m128d, b: m128d) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_saf_s(a: m128, b: m128) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_seq_d(a: m128d, b: m128d) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_seq_s(a: m128, b: m128) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_sle_d(a: m128d, b: m128d) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_sle_s(a: m128, b: m128) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_slt_d(a: m128d, b: m128d) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_slt_s(a: m128, b: m128) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_sne_d(a: m128d, b: m128d) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_sne_s(a: m128, b: m128) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_sor_d(a: m128d, b: m128d) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_sor_s(a: m128, b: m128) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_sueq_d(a: m128d, b: m128d) -> m128i;
```

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_sueq_s(a: m128, b: m128) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_sule_d(a: m128d, b: m128d) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_sule_s(a: m128, b: m128) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_sult_d(a: m128d, b: m128d) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_sult_s(a: m128, b: m128) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_sun_d(a: m128d, b: m128d) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_sune_d(a: m128d, b: m128d) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_sune_s(a: m128, b: m128) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_sun_s(a: m128, b: m128) -> m128i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/generated.rs#L3840).
