# LSX rounding logical shift right and narrow: `lsx_vsrlrn` and `lsx_vsrlrni`

LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vsrlrn`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vsrlrn_b_h(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsrlrn_h_w(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsrlrn_w_d(a: m128i, b: m128i) -> m128i;
```

## `lsx_vsrlrni`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vsrlrni_b_h(a: m128i, b: m128i, const IMM4: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsrlrni_h_w(a: m128i, b: m128i, const IMM5: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsrlrni_w_d(a: m128i, b: m128i, const IMM6: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsrlrni_d_q(a: m128i, b: m128i, const IMM7: u32) -> m128i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/generated.rs#L1864).
