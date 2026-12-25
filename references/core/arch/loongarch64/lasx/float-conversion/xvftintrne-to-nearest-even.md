# LASX float to integer, ties to even: `lasx_xvftintrne`, `lasx_xvftintrnel` and `lasx_xvftintrneh`

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvftintrne`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvftintrne_w_s(a: m256) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvftintrne_l_d(a: m256d) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvftintrne_w_d(a: m256d, b: m256d) -> m256i;
```

## `lasx_xvftintrnel`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvftintrnel_l_s(a: m256) -> m256i;
```

## `lasx_xvftintrneh`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvftintrneh_l_s(a: m256) -> m256i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L2135).
