# LASX floating-point multiply and divide: `lasx_xvfmul` and `lasx_xvfdiv`

Portable LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvfmul`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvfmul_s(a: m256, b: m256) -> m256;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfmul_d(a: m256d, b: m256d) -> m256d;
```

## `lasx_xvfdiv`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvfdiv_s(a: m256, b: m256) -> m256;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfdiv_d(a: m256d, b: m256d) -> m256d;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/portable.rs#L710).
