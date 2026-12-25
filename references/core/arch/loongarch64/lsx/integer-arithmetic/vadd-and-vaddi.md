# LSX integer add: `lsx_vadd` and `lsx_vaddi`

Portable LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vadd`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vadd_b(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vadd_h(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vadd_w(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vadd_d(a: m128i, b: m128i) -> m128i;
```

## `lsx_vaddi`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vaddi_bu(a: m128i, const IMM: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vaddi_hu(a: m128i, const IMM: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vaddi_wu(a: m128i, const IMM: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vaddi_du(a: m128i, const IMM: u32) -> m128i;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/portable.rs#L306).
