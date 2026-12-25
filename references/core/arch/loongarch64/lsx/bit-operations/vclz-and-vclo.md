# LSX count of leading zeros or ones: `lsx_vclz` and `lsx_vclo`

## `lsx_vclz`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vclz_b(a: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vclz_h(a: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vclz_w(a: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vclz_d(a: m128i) -> m128i;
```

Portable LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vclo`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vclo_b(a: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vclo_h(a: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vclo_w(a: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vclo_d(a: m128i) -> m128i;
```

LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/portable.rs#L270), [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/generated.rs).
