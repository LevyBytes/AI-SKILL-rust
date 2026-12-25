# LASX pick of one lane into a vector: `lasx_xvpickve`

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvpickve`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvpickve_w(a: m256i, const IMM3: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvpickve_d(a: m256i, const IMM2: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvpickve_d_f(a: m256d, const IMM2: u32) -> m256d;

#[target_feature(enable = "lasx")]
pub fn lasx_xvpickve_w_f(a: m256, const IMM3: u32) -> m256;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L2376).
