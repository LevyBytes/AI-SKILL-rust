# LASX floating-point multiply-add: `lasx_xvfmadd`, `lasx_xvfmsub`, `lasx_xvfnmadd` and `lasx_xvfnmsub`

Portable LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvfmadd`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvfmadd_s(a: m256, b: m256, c: m256) -> m256;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfmadd_d(a: m256d, b: m256d, c: m256d) -> m256d;
```

## `lasx_xvfmsub`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvfmsub_s(a: m256, b: m256, c: m256) -> m256;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfmsub_d(a: m256d, b: m256d, c: m256d) -> m256d;
```

## `lasx_xvfnmadd`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvfnmadd_s(a: m256, b: m256, c: m256) -> m256;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfnmadd_d(a: m256d, b: m256d, c: m256d) -> m256d;
```

## `lasx_xvfnmsub`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvfnmsub_s(a: m256, b: m256, c: m256) -> m256;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfnmsub_d(a: m256d, b: m256d, c: m256d) -> m256d;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/portable.rs#L887).
