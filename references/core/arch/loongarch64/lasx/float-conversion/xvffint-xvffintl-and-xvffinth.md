# LASX integer to float: `lasx_xvffint`, `lasx_xvffintl` and `lasx_xvffinth`

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvffint`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvffint_s_w(a: m256i) -> m256;

#[target_feature(enable = "lasx")]
pub fn lasx_xvffint_d_l(a: m256i) -> m256d;

#[target_feature(enable = "lasx")]
pub fn lasx_xvffint_s_wu(a: m256i) -> m256;

#[target_feature(enable = "lasx")]
pub fn lasx_xvffint_d_lu(a: m256i) -> m256d;

#[target_feature(enable = "lasx")]
pub fn lasx_xvffint_s_l(a: m256i, b: m256i) -> m256;
```

## `lasx_xvffintl`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvffintl_d_w(a: m256i) -> m256d;
```

## `lasx_xvffinth`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvffinth_d_w(a: m256i) -> m256d;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L1673).
