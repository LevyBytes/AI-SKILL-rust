# LSX integer less-than: `lsx_vslt` and `lsx_vslti`

Portable LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vslt`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vslt_b(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vslt_h(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vslt_w(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vslt_d(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vslt_bu(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vslt_hu(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vslt_wu(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vslt_du(a: m128i, b: m128i) -> m128i;
```

## `lsx_vslti`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vslti_bu(a: m128i, const IMM: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vslti_hu(a: m128i, const IMM: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vslti_wu(a: m128i, const IMM: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vslti_du(a: m128i, const IMM: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vslti_b(a: m128i, const IMM: i32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vslti_h(a: m128i, const IMM: i32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vslti_w(a: m128i, const IMM: i32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vslti_d(a: m128i, const IMM: i32) -> m128i;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/portable.rs#L334).
