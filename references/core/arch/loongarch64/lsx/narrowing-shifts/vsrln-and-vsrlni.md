# LSX logical shift right and narrow: `lsx_vsrln` and `lsx_vsrlni`

LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vsrln`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vsrln_b_h(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsrln_h_w(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsrln_w_d(a: m128i, b: m128i) -> m128i;
```

## `lsx_vsrlni`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vsrlni_b_h(a: m128i, b: m128i, const IMM4: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsrlni_h_w(a: m128i, b: m128i, const IMM5: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsrlni_w_d(a: m128i, b: m128i, const IMM6: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsrlni_d_q(a: m128i, b: m128i, const IMM7: u32) -> m128i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/generated.rs#L1822).
