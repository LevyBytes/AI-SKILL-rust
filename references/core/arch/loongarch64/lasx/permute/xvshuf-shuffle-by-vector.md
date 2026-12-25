# LASX shuffle controlled by a vector: `lasx_xvshuf`, with `lasx_xvshuf4i_d`

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvshuf`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvshuf_b(a: m256i, b: m256i, c: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvshuf_h(a: m256i, b: m256i, c: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvshuf_w(a: m256i, b: m256i, c: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvshuf_d(a: m256i, b: m256i, c: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvshuf4i_d(a: m256i, b: m256i, const IMM8: u32) -> m256i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L1341).
