# LSX floating-point add and subtract: `lsx_vfadd` and `lsx_vfsub`

Portable LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vfadd`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vfadd_s(a: m128, b: m128) -> m128;

#[target_feature(enable = "lsx")]
pub fn lsx_vfadd_d(a: m128d, b: m128d) -> m128d;
```

## `lsx_vfsub`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vfsub_s(a: m128, b: m128) -> m128;

#[target_feature(enable = "lsx")]
pub fn lsx_vfsub_d(a: m128d, b: m128d) -> m128d;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/portable.rs#L376).
