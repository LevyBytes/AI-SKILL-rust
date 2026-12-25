# LSX quiet floating-point comparisons: `lsx_vfcmp_c*`

LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vfcmp`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_caf_d(a: m128d, b: m128d) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_caf_s(a: m128, b: m128) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_ceq_d(a: m128d, b: m128d) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_ceq_s(a: m128, b: m128) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_cle_d(a: m128d, b: m128d) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_cle_s(a: m128, b: m128) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_clt_d(a: m128d, b: m128d) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_clt_s(a: m128, b: m128) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_cne_d(a: m128d, b: m128d) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_cne_s(a: m128, b: m128) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_cor_d(a: m128d, b: m128d) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_cor_s(a: m128, b: m128) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_cueq_d(a: m128d, b: m128d) -> m128i;
```

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_cueq_s(a: m128, b: m128) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_cule_d(a: m128d, b: m128d) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_cule_s(a: m128, b: m128) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_cult_d(a: m128d, b: m128d) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_cult_s(a: m128, b: m128) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_cun_d(a: m128d, b: m128d) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_cune_d(a: m128d, b: m128d) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_cune_s(a: m128, b: m128) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcmp_cun_s(a: m128, b: m128) -> m128i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/generated.rs#L3686).
