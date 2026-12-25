# LASX rounding to whole floats: `lasx_xvfrint`, `lasx_xvfrintrne`, `lasx_xvfrintrm`, `lasx_xvfrintrp` and `lasx_xvfrintrz`

## `lasx_xvfrint`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvfrint_s(a: m256) -> m256;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfrint_d(a: m256d) -> m256d;
```

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvfrintrne`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvfrintrne_s(a: m256) -> m256;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfrintrne_d(a: m256d) -> m256d;
```

## `lasx_xvfrintrm`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvfrintrm_s(a: m256) -> m256;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfrintrm_d(a: m256d) -> m256d;
```

Portable LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvfrintrp`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvfrintrp_s(a: m256) -> m256;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfrintrp_d(a: m256d) -> m256d;
```

## `lasx_xvfrintrz`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvfrintrz_s(a: m256) -> m256;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfrintrz_d(a: m256d) -> m256d;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L1561), [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/portable.rs).
