# LSX single-bit clear, set and flip: `lsx_vbitclr`, `lsx_vbitset` and `lsx_vbitrev`

Portable LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vbitclr`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vbitclr_b(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vbitclr_h(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vbitclr_w(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vbitclr_d(a: m128i, b: m128i) -> m128i;
```

## `lsx_vbitset`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vbitset_b(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vbitset_h(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vbitset_w(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vbitset_d(a: m128i, b: m128i) -> m128i;
```

## `lsx_vbitrev`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vbitrev_b(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vbitrev_h(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vbitrev_w(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vbitrev_d(a: m128i, b: m128i) -> m128i;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/portable.rs#L400).
