# LSX integer subtract: `lsx_vsub` and `lsx_vsubi`

## `lsx_vsub`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vsub_b(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsub_h(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsub_w(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsub_d(a: m128i, b: m128i) -> m128i;
```

Portable LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vsubi`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vsubi_bu(a: m128i, const IMM5: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsubi_hu(a: m128i, const IMM5: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsubi_wu(a: m128i, const IMM5: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsubi_du(a: m128i, const IMM5: u32) -> m128i;
```

LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/portable.rs#L310), [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/generated.rs).
