# LSX saturating and rounding arithmetic shift right and narrow: `lsx_vssrarn` and `lsx_vssrarni`

LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vssrarn`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vssrarn_b_h(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vssrarn_h_w(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vssrarn_w_d(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vssrarn_bu_h(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vssrarn_hu_w(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vssrarn_wu_d(a: m128i, b: m128i) -> m128i;
```

## `lsx_vssrarni`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vssrarni_b_h(a: m128i, b: m128i, const IMM4: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vssrarni_h_w(a: m128i, b: m128i, const IMM5: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vssrarni_w_d(a: m128i, b: m128i, const IMM6: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vssrarni_d_q(a: m128i, b: m128i, const IMM7: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vssrarni_bu_h(a: m128i, b: m128i, const IMM4: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vssrarni_hu_w(a: m128i, b: m128i, const IMM5: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vssrarni_wu_d(a: m128i, b: m128i, const IMM6: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vssrarni_du_q(a: m128i, b: m128i, const IMM7: u32) -> m128i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/generated.rs#L1780).
