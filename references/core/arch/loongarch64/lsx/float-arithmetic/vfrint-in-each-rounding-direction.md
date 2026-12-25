# LSX rounding to whole floats: `lsx_vfrint`, `lsx_vfrintrne`, `lsx_vfrintrm`, `lsx_vfrintrp` and `lsx_vfrintrz`

## `lsx_vfrint`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vfrint_s(a: m128) -> m128;

#[target_feature(enable = "lsx")]
pub fn lsx_vfrint_d(a: m128d) -> m128d;
```

LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vfrintrne`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vfrintrne_s(a: m128) -> m128;

#[target_feature(enable = "lsx")]
pub fn lsx_vfrintrne_d(a: m128d) -> m128d;
```

## `lsx_vfrintrm`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vfrintrm_s(a: m128) -> m128;

#[target_feature(enable = "lsx")]
pub fn lsx_vfrintrm_d(a: m128d) -> m128d;
```

Portable LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vfrintrp`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vfrintrp_s(a: m128) -> m128;

#[target_feature(enable = "lsx")]
pub fn lsx_vfrintrp_d(a: m128d) -> m128d;
```

## `lsx_vfrintrz`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vfrintrz_s(a: m128) -> m128;

#[target_feature(enable = "lsx")]
pub fn lsx_vfrintrz_d(a: m128d) -> m128d;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/generated.rs#L1502), [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/portable.rs).
