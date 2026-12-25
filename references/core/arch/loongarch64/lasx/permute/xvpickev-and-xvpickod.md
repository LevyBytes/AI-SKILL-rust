# LASX pick of even or odd lanes: `lasx_xvpickev` and `lasx_xvpickod`

Portable LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvpickev`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvpickev_b(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvpickev_h(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvpickev_w(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvpickev_d(a: m256i, b: m256i) -> m256i;
```

## `lasx_xvpickod`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvpickod_b(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvpickod_h(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvpickod_w(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvpickod_d(a: m256i, b: m256i) -> m256i;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/portable.rs#L778).
