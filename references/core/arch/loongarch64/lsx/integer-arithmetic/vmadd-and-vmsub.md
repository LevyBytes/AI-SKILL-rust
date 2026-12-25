# LSX integer multiply-accumulate: `lsx_vmadd` and `lsx_vmsub`

Portable LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vmadd`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vmadd_b(a: m128i, b: m128i, c: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vmadd_h(a: m128i, b: m128i, c: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vmadd_w(a: m128i, b: m128i, c: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vmadd_d(a: m128i, b: m128i, c: m128i) -> m128i;
```

## `lsx_vmsub`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vmsub_b(a: m128i, b: m128i, c: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vmsub_h(a: m128i, b: m128i, c: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vmsub_w(a: m128i, b: m128i, c: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vmsub_d(a: m128i, b: m128i, c: m128i) -> m128i;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/portable.rs#L553).
