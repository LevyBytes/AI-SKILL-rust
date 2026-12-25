# LSX sign and zero extension: `lsx_vexth` and `lsx_vextl`

LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vexth`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vexth_h_b(a: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vexth_w_h(a: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vexth_d_w(a: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vexth_q_d(a: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vexth_hu_bu(a: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vexth_wu_hu(a: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vexth_du_wu(a: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vexth_qu_du(a: m128i) -> m128i;
```

## `lsx_vextl`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vextl_q_d(a: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vextl_qu_du(a: m128i) -> m128i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/generated.rs#L3056).
