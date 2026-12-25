# LASX extension with a shift left: `lasx_xvsllwil`

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvsllwil`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvsllwil_h_b(a: m256i, const IMM3: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsllwil_w_h(a: m256i, const IMM4: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsllwil_d_w(a: m256i, const IMM5: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsllwil_hu_bu(a: m256i, const IMM3: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsllwil_wu_hu(a: m256i, const IMM4: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsllwil_du_wu(a: m256i, const IMM5: u32) -> m256i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L1739).
