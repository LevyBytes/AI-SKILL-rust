# LoongArch approximate reciprocals: `frecipe_s`, `frecipe_d`, `frsqrte_s` and `frsqrte_d`

LoongArch shared system intrinsics, `std::arch::loongarch32` and `loongarch64`. Nightly-only: `stdarch_loongarch`.

## `frecipe_s`

```rust
/// Calculate the approximate single-precision result of 1.0 divided
#[target_feature(enable = "frecipe")]
pub fn frecipe_s(a: f32) -> f32;
```

## `frecipe_d`

```rust
/// Calculate the approximate double-precision result of 1.0 divided
#[target_feature(enable = "frecipe")]
pub fn frecipe_d(a: f64) -> f64;
```

## `frsqrte_s`

```rust
/// Calculate the approximate single-precision result of dividing 1.0 by the square root
#[target_feature(enable = "frecipe")]
pub fn frsqrte_s(a: f32) -> f32;
```

## `frsqrte_d`

```rust
/// Calculate the approximate double-precision result of dividing 1.0 by the square root
#[target_feature(enable = "frecipe")]
pub fn frsqrte_d(a: f64) -> f64;
```

Source: [`loongarch_shared`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch_shared/mod.rs#L162).
