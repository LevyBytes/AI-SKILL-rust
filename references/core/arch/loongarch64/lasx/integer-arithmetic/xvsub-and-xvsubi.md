# LASX integer subtract: `lasx_xvsub` and `lasx_xvsubi`

## `lasx_xvsub`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvsub_b(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsub_h(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsub_w(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsub_d(a: m256i, b: m256i) -> m256i;
```

Portable LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvsubi`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvsubi_bu(a: m256i, const IMM5: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsubi_hu(a: m256i, const IMM5: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsubi_wu(a: m256i, const IMM5: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsubi_du(a: m256i, const IMM5: u32) -> m256i;
```

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/portable.rs#L640), [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs).
