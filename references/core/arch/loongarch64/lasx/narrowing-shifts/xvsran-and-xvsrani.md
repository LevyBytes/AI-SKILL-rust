# LASX arithmetic shift right and narrow: `lasx_xvsran` and `lasx_xvsrani`

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvsran`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvsran_b_h(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsran_h_w(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsran_w_d(a: m256i, b: m256i) -> m256i;
```

## `lasx_xvsrani`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvsrani_b_h(a: m256i, b: m256i, const IMM4: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsrani_h_w(a: m256i, b: m256i, const IMM5: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsrani_w_d(a: m256i, b: m256i, const IMM6: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsrani_d_q(a: m256i, b: m256i, const IMM7: u32) -> m256i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L1792).
