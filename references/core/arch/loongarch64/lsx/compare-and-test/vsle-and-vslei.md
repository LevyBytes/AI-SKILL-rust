# LSX integer less-than-or-equal: `lsx_vsle` and `lsx_vslei`

Portable LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vsle`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vsle_b(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsle_h(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsle_w(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsle_d(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsle_bu(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsle_hu(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsle_wu(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsle_du(a: m128i, b: m128i) -> m128i;
```

## `lsx_vslei`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vslei_bu(a: m128i, const IMM: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vslei_hu(a: m128i, const IMM: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vslei_wu(a: m128i, const IMM: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vslei_du(a: m128i, const IMM: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vslei_b(a: m128i, const IMM: i32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vslei_h(a: m128i, const IMM: i32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vslei_w(a: m128i, const IMM: i32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vslei_d(a: m128i, const IMM: i32) -> m128i;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/portable.rs#L342).
