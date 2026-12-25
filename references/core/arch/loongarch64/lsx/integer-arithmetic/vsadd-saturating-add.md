# LSX saturating add: `lsx_vsadd`

Portable LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vsadd`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vsadd_b(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsadd_h(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsadd_w(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsadd_d(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsadd_bu(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsadd_hu(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsadd_wu(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsadd_du(a: m128i, b: m128i) -> m128i;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/portable.rs#L412).
