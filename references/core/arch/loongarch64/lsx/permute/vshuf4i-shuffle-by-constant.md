# LSX shuffle by a constant: `lsx_vshuf4i`

Portable LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vshuf`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vshuf4i_b(a: m128i, const IMM: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vshuf4i_h(a: m128i, const IMM: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vshuf4i_w(a: m128i, const IMM: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vshuf4i_d(a: m128i, b: m128i, const IMM: u32) -> m128i;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/portable.rs#L517).
