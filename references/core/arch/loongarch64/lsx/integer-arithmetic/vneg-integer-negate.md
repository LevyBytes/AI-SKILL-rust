# LSX integer negate: `lsx_vneg`

Portable LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vneg`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vneg_b(a: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vneg_h(a: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vneg_w(a: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vneg_d(a: m128i) -> m128i;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/portable.rs#L274).
