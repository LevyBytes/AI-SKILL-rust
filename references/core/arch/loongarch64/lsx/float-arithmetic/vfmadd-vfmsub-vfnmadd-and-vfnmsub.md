# LSX floating-point multiply-add: `lsx_vfmadd`, `lsx_vfmsub`, `lsx_vfnmadd` and `lsx_vfnmsub`

Portable LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vfmadd`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vfmadd_s(a: m128, b: m128, c: m128) -> m128;

#[target_feature(enable = "lsx")]
pub fn lsx_vfmadd_d(a: m128d, b: m128d, c: m128d) -> m128d;
```

## `lsx_vfmsub`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vfmsub_s(a: m128, b: m128, c: m128) -> m128;

#[target_feature(enable = "lsx")]
pub fn lsx_vfmsub_d(a: m128d, b: m128d, c: m128d) -> m128d;
```

## `lsx_vfnmadd`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vfnmadd_s(a: m128, b: m128, c: m128) -> m128;

#[target_feature(enable = "lsx")]
pub fn lsx_vfnmadd_d(a: m128d, b: m128d, c: m128d) -> m128d;
```

## `lsx_vfnmsub`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vfnmsub_s(a: m128, b: m128, c: m128) -> m128;

#[target_feature(enable = "lsx")]
pub fn lsx_vfnmsub_d(a: m128d, b: m128d, c: m128d) -> m128d;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/portable.rs#L561).
