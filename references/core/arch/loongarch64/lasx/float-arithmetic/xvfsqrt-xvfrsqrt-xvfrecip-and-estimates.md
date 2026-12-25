# LASX square roots and reciprocals: `lasx_xvfsqrt`, `lasx_xvfrsqrt`, `lasx_xvfrecip`, `lasx_xvfrsqrte` and `lasx_xvfrecipe`

## `lasx_xvfsqrt`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvfsqrt_s(a: m256) -> m256;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfsqrt_d(a: m256d) -> m256d;
```

Portable LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvfrsqrt`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvfrsqrt_s(a: m256) -> m256;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfrsqrt_d(a: m256d) -> m256d;
```

## `lasx_xvfrecip`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvfrecip_s(a: m256) -> m256;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfrecip_d(a: m256d) -> m256d;
```

## `lasx_xvfrsqrte`

```rust
#[target_feature(enable = "lasx,frecipe")]
pub fn lasx_xvfrsqrte_s(a: m256) -> m256;

#[target_feature(enable = "lasx,frecipe")]
pub fn lasx_xvfrsqrte_d(a: m256d) -> m256d;
```

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvfrecipe`

```rust
#[target_feature(enable = "lasx,frecipe")]
pub fn lasx_xvfrecipe_s(a: m256) -> m256;

#[target_feature(enable = "lasx,frecipe")]
pub fn lasx_xvfrecipe_d(a: m256d) -> m256d;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/portable.rs#L603), [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs).
