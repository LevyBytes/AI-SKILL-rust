# LSX move of one lane between vectors: `lsx_vextrins`

LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vextrins`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vextrins_b(a: m128i, b: m128i, const IMM8: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vextrins_h(a: m128i, b: m128i, const IMM8: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vextrins_w(a: m128i, b: m128i, const IMM8: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vextrins_d(a: m128i, b: m128i, const IMM8: u32) -> m128i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/generated.rs#L1939).
