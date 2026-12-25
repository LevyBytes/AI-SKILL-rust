# LSX rounding logical shift right: `lsx_vsrlr` and `lsx_vsrlri`

LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vsrlr`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vsrlr_b(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsrlr_h(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsrlr_w(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsrlr_d(a: m128i, b: m128i) -> m128i;
```

## `lsx_vsrlri`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vsrlri_b(a: m128i, const IMM3: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsrlri_h(a: m128i, const IMM4: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsrlri_w(a: m128i, const IMM5: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsrlri_d(a: m128i, const IMM6: u32) -> m128i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/generated.rs#L897).
