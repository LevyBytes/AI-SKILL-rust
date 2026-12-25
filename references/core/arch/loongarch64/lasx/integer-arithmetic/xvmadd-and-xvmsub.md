# LASX integer multiply-accumulate: `lasx_xvmadd` and `lasx_xvmsub`

Portable LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvmadd`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvmadd_b(a: m256i, b: m256i, c: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvmadd_h(a: m256i, b: m256i, c: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvmadd_w(a: m256i, b: m256i, c: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvmadd_d(a: m256i, b: m256i, c: m256i) -> m256i;
```

## `lasx_xvmsub`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvmsub_b(a: m256i, b: m256i, c: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvmsub_h(a: m256i, b: m256i, c: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvmsub_w(a: m256i, b: m256i, c: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvmsub_d(a: m256i, b: m256i, c: m256i) -> m256i;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/portable.rs#L879).
