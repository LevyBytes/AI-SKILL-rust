# LASX conversion between float widths: `lasx_xvfcvt`, `lasx_xvfcvth` and `lasx_xvfcvtl`

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvfcvt`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvfcvt_h_s(a: m256, b: m256) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcvt_s_d(a: m256d, b: m256d) -> m256;
```

## `lasx_xvfcvth`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvfcvth_s_h(a: m256i) -> m256;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcvth_d_s(a: m256) -> m256d;
```

## `lasx_xvfcvtl`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvfcvtl_s_h(a: m256i) -> m256;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfcvtl_d_s(a: m256) -> m256d;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L1449).
