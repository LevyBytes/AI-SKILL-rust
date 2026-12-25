# LSX pick of even or odd lanes: `lsx_vpickev` and `lsx_vpickod`

Portable LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vpickev`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vpickev_b(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vpickev_h(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vpickev_w(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vpickev_d(a: m128i, b: m128i) -> m128i;
```

## `lsx_vpickod`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vpickod_b(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vpickod_h(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vpickod_w(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vpickod_d(a: m128i, b: m128i) -> m128i;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/portable.rs#L448).
