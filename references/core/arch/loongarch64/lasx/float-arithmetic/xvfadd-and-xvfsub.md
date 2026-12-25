# LASX floating-point add and subtract: `lasx_xvfadd` and `lasx_xvfsub`

Portable LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvfadd`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvfadd_s(a: m256, b: m256) -> m256;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfadd_d(a: m256d, b: m256d) -> m256d;
```

## `lasx_xvfsub`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvfsub_s(a: m256, b: m256) -> m256;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfsub_d(a: m256d, b: m256d) -> m256d;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/portable.rs#L706).
