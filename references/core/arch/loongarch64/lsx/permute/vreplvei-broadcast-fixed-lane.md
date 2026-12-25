# LSX broadcast of a fixed lane: `lsx_vreplvei`

Portable LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vreplvei`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vreplvei_b(a: m128i, const IMM: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vreplvei_h(a: m128i, const IMM: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vreplvei_w(a: m128i, const IMM: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vreplvei_d(a: m128i, const IMM: u32) -> m128i;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/portable.rs#L513).
