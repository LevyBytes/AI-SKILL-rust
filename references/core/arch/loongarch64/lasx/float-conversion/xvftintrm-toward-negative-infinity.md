# LASX float to integer, rounding down: `lasx_xvftintrm`, `lasx_xvftintrml` and `lasx_xvftintrmh`

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvftintrm`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvftintrm_w_s(a: m256) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvftintrm_l_d(a: m256d) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvftintrm_w_d(a: m256d, b: m256d) -> m256i;
```

## `lasx_xvftintrml`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvftintrml_l_s(a: m256) -> m256i;
```

## `lasx_xvftintrmh`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvftintrmh_l_s(a: m256) -> m256i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L2163).
