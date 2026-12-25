# LSX integer minimum: `lsx_vmin` and `lsx_vmini`

Portable LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vmin`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vmin_b(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vmin_h(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vmin_w(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vmin_d(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vmin_bu(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vmin_hu(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vmin_wu(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vmin_du(a: m128i, b: m128i) -> m128i;
```

## `lsx_vmini`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vmini_bu(a: m128i, const IMM: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vmini_hu(a: m128i, const IMM: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vmini_wu(a: m128i, const IMM: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vmini_du(a: m128i, const IMM: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vmini_b(a: m128i, const IMM: i32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vmini_h(a: m128i, const IMM: i32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vmini_w(a: m128i, const IMM: i32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vmini_d(a: m128i, const IMM: i32) -> m128i;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/portable.rs#L322).
