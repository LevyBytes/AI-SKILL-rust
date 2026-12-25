# LSX floating-point maximum and minimum: `lsx_vfmax`, `lsx_vfmin`, `lsx_vfmaxa` and `lsx_vfmina`

LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vfmax`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vfmax_s(a: m128, b: m128) -> m128;

#[target_feature(enable = "lsx")]
pub fn lsx_vfmax_d(a: m128d, b: m128d) -> m128d;
```

## `lsx_vfmin`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vfmin_s(a: m128, b: m128) -> m128;

#[target_feature(enable = "lsx")]
pub fn lsx_vfmin_d(a: m128d, b: m128d) -> m128d;
```

## `lsx_vfmaxa`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vfmaxa_s(a: m128, b: m128) -> m128;

#[target_feature(enable = "lsx")]
pub fn lsx_vfmaxa_d(a: m128d, b: m128d) -> m128d;
```

## `lsx_vfmina`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vfmina_s(a: m128, b: m128) -> m128;

#[target_feature(enable = "lsx")]
pub fn lsx_vfmina_d(a: m128d, b: m128d) -> m128d;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/generated.rs#L1432).
