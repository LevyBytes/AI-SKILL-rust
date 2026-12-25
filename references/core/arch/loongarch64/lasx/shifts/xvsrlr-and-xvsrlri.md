# LASX rounding logical shift right: `lasx_xvsrlr` and `lasx_xvsrlri`

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvsrlr`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvsrlr_b(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsrlr_h(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsrlr_w(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsrlr_d(a: m256i, b: m256i) -> m256i;
```

## `lasx_xvsrlri`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvsrlri_b(a: m256i, const IMM3: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsrlri_h(a: m256i, const IMM4: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsrlri_w(a: m256i, const IMM5: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsrlri_d(a: m256i, const IMM6: u32) -> m256i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L977).
