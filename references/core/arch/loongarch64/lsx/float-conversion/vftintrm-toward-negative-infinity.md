# LSX float to integer, rounding down: `lsx_vftintrm`, `lsx_vftintrml` and `lsx_vftintrmh`

LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vftintrm`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vftintrm_w_s(a: m128) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vftintrm_l_d(a: m128d) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vftintrm_w_d(a: m128d, b: m128d) -> m128i;
```

## `lsx_vftintrml`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vftintrml_l_s(a: m128) -> m128i;
```

## `lsx_vftintrmh`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vftintrmh_l_s(a: m128) -> m128i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/generated.rs#L2058).
