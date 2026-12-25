# LSX float to integer toward zero: `lsx_vftintrz`, `lsx_vftintrzl` and `lsx_vftintrzh`

LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vftintrz`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vftintrz_w_s(a: m128) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vftintrz_l_d(a: m128d) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vftintrz_wu_s(a: m128) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vftintrz_lu_d(a: m128d) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vftintrz_w_d(a: m128d, b: m128d) -> m128i;
```

## `lsx_vftintrzl`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vftintrzl_l_s(a: m128) -> m128i;
```

## `lsx_vftintrzh`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vftintrzh_l_s(a: m128) -> m128i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/generated.rs#L1586).
