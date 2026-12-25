# LSX float to integer, ties to even: `lsx_vftintrne`, `lsx_vftintrnel` and `lsx_vftintrneh`

LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vftintrne`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vftintrne_w_s(a: m128) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vftintrne_l_d(a: m128d) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vftintrne_w_d(a: m128d, b: m128d) -> m128i;
```

## `lsx_vftintrnel`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vftintrnel_l_s(a: m128) -> m128i;
```

## `lsx_vftintrneh`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vftintrneh_l_s(a: m128) -> m128i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/generated.rs#L2030).
