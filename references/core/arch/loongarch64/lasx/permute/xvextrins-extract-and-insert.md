# LASX move of one lane between vectors: `lasx_xvextrins`

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvextrins`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvextrins_b(a: m256i, b: m256i, const IMM8: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvextrins_h(a: m256i, b: m256i, const IMM8: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvextrins_w(a: m256i, b: m256i, const IMM8: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvextrins_d(a: m256i, b: m256i, const IMM8: u32) -> m256i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L2044).
