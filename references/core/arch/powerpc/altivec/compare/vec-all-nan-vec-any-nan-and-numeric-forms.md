# AltiVec NaN predicates: `vec_all_nan`, `vec_any_nan`, `vec_all_numeric` and `vec_any_numeric`

AltiVec intrinsics, `std::arch::powerpc` and `powerpc64`. Nightly-only: `stdarch_powerpc`.

## `vec_all_nan`

```rust
/// All Elements Not a Number
#[target_feature(enable = "altivec")]
pub unsafe fn vec_all_nan(a: vector_float) -> bool;
```

## `vec_any_nan`

```rust
/// Any Elements Not a Number
#[target_feature(enable = "altivec")]
pub unsafe fn vec_any_nan(a: vector_float) -> bool;
```

## `vec_all_numeric`

```rust
/// All Elements Numeric
#[target_feature(enable = "altivec")]
pub unsafe fn vec_all_numeric(a: vector_float) -> bool;
```

## `vec_any_numeric`

```rust
/// Any Elements Numeric
#[target_feature(enable = "altivec")]
pub unsafe fn vec_any_numeric(a: vector_float) -> bool;
```

Source: [`altivec.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/powerpc/altivec.rs#L4487).
