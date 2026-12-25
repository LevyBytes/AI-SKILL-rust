# LASX float to integer toward zero: `lasx_xvftintrz`, `lasx_xvftintrzl` and `lasx_xvftintrzh`

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvftintrz`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvftintrz_w_s(a: m256) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvftintrz_l_d(a: m256d) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvftintrz_wu_s(a: m256) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvftintrz_lu_d(a: m256d) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvftintrz_w_d(a: m256d, b: m256d) -> m256i;
```

## `lasx_xvftintrzl`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvftintrzl_l_s(a: m256) -> m256i;
```

## `lasx_xvftintrzh`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvftintrzh_l_s(a: m256) -> m256i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L1645).
