# LASX integer equality: `lasx_xvseq` and `lasx_xvseqi`

Portable LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvseq`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvseq_b(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvseq_h(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvseq_w(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvseq_d(a: m256i, b: m256i) -> m256i;
```

## `lasx_xvseqi`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvseqi_b(a: m256i, const IMM: i32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvseqi_h(a: m256i, const IMM: i32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvseqi_w(a: m256i, const IMM: i32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvseqi_d(a: m256i, const IMM: i32) -> m256i;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/portable.rs#L660).
