# LSX shuffle controlled by a vector: `lsx_vshuf`

LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vshuf`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vshuf_h(a: m128i, b: m128i, c: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vshuf_w(a: m128i, b: m128i, c: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vshuf_d(a: m128i, b: m128i, c: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vshuf_b(a: m128i, b: m128i, c: m128i) -> m128i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/generated.rs#L1289).
