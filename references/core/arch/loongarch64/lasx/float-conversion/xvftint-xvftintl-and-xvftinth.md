# LASX float to integer without a named rounding mode: `lasx_xvftint`, `lasx_xvftintl` and `lasx_xvftinth`

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvftint`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvftint_w_s(a: m256) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvftint_l_d(a: m256d) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvftint_wu_s(a: m256) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvftint_lu_d(a: m256d) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvftint_w_d(a: m256d, b: m256d) -> m256i;
```

## `lasx_xvftintl`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvftintl_l_s(a: m256) -> m256i;
```

## `lasx_xvftinth`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvftinth_l_s(a: m256) -> m256i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L1617).
