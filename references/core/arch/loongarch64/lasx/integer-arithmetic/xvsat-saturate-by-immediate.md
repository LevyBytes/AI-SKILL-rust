# LASX saturation with an immediate: `lasx_xvsat`

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvsat`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvsat_b(a: m256i, const IMM3: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsat_h(a: m256i, const IMM4: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsat_w(a: m256i, const IMM5: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsat_d(a: m256i, const IMM6: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsat_bu(a: m256i, const IMM3: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsat_hu(a: m256i, const IMM4: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsat_wu(a: m256i, const IMM5: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsat_du(a: m256i, const IMM6: u32) -> m256i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L1186).
