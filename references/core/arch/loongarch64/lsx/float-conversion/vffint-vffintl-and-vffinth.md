# LSX integer to float: `lsx_vffint`, `lsx_vffintl` and `lsx_vffinth`

LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vffint`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vffint_s_w(a: m128i) -> m128;

#[target_feature(enable = "lsx")]
pub fn lsx_vffint_d_l(a: m128i) -> m128d;

#[target_feature(enable = "lsx")]
pub fn lsx_vffint_s_wu(a: m128i) -> m128;

#[target_feature(enable = "lsx")]
pub fn lsx_vffint_d_lu(a: m128i) -> m128d;

#[target_feature(enable = "lsx")]
pub fn lsx_vffint_s_l(a: m128i, b: m128i) -> m128;
```

## `lsx_vffintl`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vffintl_d_w(a: m128i) -> m128d;
```

## `lsx_vffinth`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vffinth_d_w(a: m128i) -> m128d;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/generated.rs#L1614).
