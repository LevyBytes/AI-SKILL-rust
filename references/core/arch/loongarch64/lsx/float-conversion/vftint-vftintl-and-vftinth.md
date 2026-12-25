# LSX float to integer without a named rounding mode: `lsx_vftint`, `lsx_vftintl` and `lsx_vftinth`

LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vftint`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vftint_w_s(a: m128) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vftint_l_d(a: m128d) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vftint_wu_s(a: m128) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vftint_lu_d(a: m128d) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vftint_w_d(a: m128d, b: m128d) -> m128i;
```

## `lsx_vftintl`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vftintl_l_s(a: m128) -> m128i;
```

## `lsx_vftinth`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vftinth_l_s(a: m128) -> m128i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/generated.rs#L1558).
