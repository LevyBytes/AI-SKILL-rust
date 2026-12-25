# LASX count of leading zeros or ones: `lasx_xvclz` and `lasx_xvclo`

## `lasx_xvclz`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvclz_b(a: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvclz_h(a: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvclz_w(a: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvclz_d(a: m256i) -> m256i;
```

Portable LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvclo`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvclo_b(a: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvclo_h(a: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvclo_w(a: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvclo_d(a: m256i) -> m256i;
```

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/portable.rs#L595), [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs).
