# LSX integer maximum: `lsx_vmax` and `lsx_vmaxi`

Portable LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vmax`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vmax_b(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vmax_h(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vmax_w(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vmax_d(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vmax_bu(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vmax_hu(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vmax_wu(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vmax_du(a: m128i, b: m128i) -> m128i;
```

## `lsx_vmaxi`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vmaxi_bu(a: m128i, const IMM: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vmaxi_hu(a: m128i, const IMM: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vmaxi_wu(a: m128i, const IMM: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vmaxi_du(a: m128i, const IMM: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vmaxi_b(a: m128i, const IMM: i32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vmaxi_h(a: m128i, const IMM: i32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vmaxi_w(a: m128i, const IMM: i32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vmaxi_d(a: m128i, const IMM: i32) -> m128i;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/portable.rs#L314).
