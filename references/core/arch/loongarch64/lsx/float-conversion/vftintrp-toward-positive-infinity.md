# LSX float to integer, rounding up: `lsx_vftintrp`, `lsx_vftintrpl` and `lsx_vftintrph`

LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vftintrp`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vftintrp_w_s(a: m128) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vftintrp_l_d(a: m128d) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vftintrp_w_d(a: m128d, b: m128d) -> m128i;
```

## `lsx_vftintrpl`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vftintrpl_l_s(a: m128) -> m128i;
```

## `lsx_vftintrph`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vftintrph_l_s(a: m128) -> m128i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/generated.rs#L2044).
