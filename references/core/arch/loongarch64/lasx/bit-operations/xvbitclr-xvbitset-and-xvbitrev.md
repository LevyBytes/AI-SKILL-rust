# LASX single-bit clear, set and flip: `lasx_xvbitclr`, `lasx_xvbitset` and `lasx_xvbitrev`

Portable LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvbitclr`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvbitclr_b(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvbitclr_h(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvbitclr_w(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvbitclr_d(a: m256i, b: m256i) -> m256i;
```

## `lasx_xvbitset`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvbitset_b(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvbitset_h(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvbitset_w(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvbitset_d(a: m256i, b: m256i) -> m256i;
```

## `lasx_xvbitrev`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvbitrev_b(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvbitrev_h(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvbitrev_w(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvbitrev_d(a: m256i, b: m256i) -> m256i;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/portable.rs#L730).
