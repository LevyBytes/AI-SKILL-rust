# LASX single-bit clear, set and flip at a constant position: `lasx_xvbitclri`, `lasx_xvbitseti` and `lasx_xvbitrevi`

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvbitclri`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvbitclri_b(a: m256i, const IMM3: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvbitclri_h(a: m256i, const IMM4: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvbitclri_w(a: m256i, const IMM5: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvbitclri_d(a: m256i, const IMM6: u32) -> m256i;
```

## `lasx_xvbitseti`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvbitseti_b(a: m256i, const IMM3: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvbitseti_h(a: m256i, const IMM4: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvbitseti_w(a: m256i, const IMM5: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvbitseti_d(a: m256i, const IMM6: u32) -> m256i;
```

## `lasx_xvbitrevi`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvbitrevi_b(a: m256i, const IMM3: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvbitrevi_h(a: m256i, const IMM4: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvbitrevi_w(a: m256i, const IMM5: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvbitrevi_d(a: m256i, const IMM6: u32) -> m256i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L1042).
