# LASX floating-point maximum and minimum: `lasx_xvfmax`, `lasx_xvfmin`, `lasx_xvfmaxa` and `lasx_xvfmina`

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvfmax`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvfmax_s(a: m256, b: m256) -> m256;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfmax_d(a: m256d, b: m256d) -> m256d;
```

## `lasx_xvfmin`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvfmin_s(a: m256, b: m256) -> m256;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfmin_d(a: m256d, b: m256d) -> m256d;
```

## `lasx_xvfmaxa`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvfmaxa_s(a: m256, b: m256) -> m256;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfmaxa_d(a: m256d, b: m256d) -> m256d;
```

## `lasx_xvfmina`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvfmina_s(a: m256, b: m256) -> m256;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfmina_d(a: m256d, b: m256d) -> m256d;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L1491).
