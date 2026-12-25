# LSX conversion between float widths: `lsx_vfcvt`, `lsx_vfcvth` and `lsx_vfcvtl`

LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vfcvt`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vfcvt_h_s(a: m128, b: m128) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcvt_s_d(a: m128d, b: m128d) -> m128;
```

## `lsx_vfcvth`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vfcvth_s_h(a: m128i) -> m128;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcvth_d_s(a: m128) -> m128d;
```

## `lsx_vfcvtl`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vfcvtl_s_h(a: m128i) -> m128;

#[target_feature(enable = "lsx")]
pub fn lsx_vfcvtl_d_s(a: m128) -> m128d;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/generated.rs#L1390).
