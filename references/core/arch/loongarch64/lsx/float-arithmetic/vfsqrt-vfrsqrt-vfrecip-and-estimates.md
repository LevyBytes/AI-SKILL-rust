# LSX square roots and reciprocals: `lsx_vfsqrt`, `lsx_vfrsqrt`, `lsx_vfrecip`, `lsx_vfrsqrte` and `lsx_vfrecipe`

## `lsx_vfsqrt`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vfsqrt_s(a: m128) -> m128;

#[target_feature(enable = "lsx")]
pub fn lsx_vfsqrt_d(a: m128d) -> m128d;
```

Portable LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vfrsqrt`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vfrsqrt_s(a: m128) -> m128;

#[target_feature(enable = "lsx")]
pub fn lsx_vfrsqrt_d(a: m128d) -> m128d;
```

## `lsx_vfrecip`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vfrecip_s(a: m128) -> m128;

#[target_feature(enable = "lsx")]
pub fn lsx_vfrecip_d(a: m128d) -> m128d;
```

## `lsx_vfrsqrte`

```rust
#[target_feature(enable = "lsx,frecipe")]
pub fn lsx_vfrsqrte_s(a: m128) -> m128;

#[target_feature(enable = "lsx,frecipe")]
pub fn lsx_vfrsqrte_d(a: m128d) -> m128d;
```

LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vfrecipe`

```rust
#[target_feature(enable = "lsx,frecipe")]
pub fn lsx_vfrecipe_s(a: m128) -> m128;

#[target_feature(enable = "lsx,frecipe")]
pub fn lsx_vfrecipe_d(a: m128d) -> m128d;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/portable.rs#L278), [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/generated.rs).
