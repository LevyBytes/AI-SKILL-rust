# AltiVec not-less-than predicates: `vec_all_nlt`, `vec_any_nlt`, `vec_all_nle` and `vec_any_nle`

AltiVec intrinsics, `std::arch::powerpc` and `powerpc64`. Nightly-only: `stdarch_powerpc`.

## `vec_all_nlt`

```rust
/// All Elements Not Less Than
#[target_feature(enable = "altivec")]
pub unsafe fn vec_all_nlt(a: vector_float, b: vector_float) -> bool;
```

## `vec_any_nlt`

```rust
/// Any Elements Not Less Than
#[target_feature(enable = "altivec")]
pub unsafe fn vec_any_nlt(a: vector_float, b: vector_float) -> bool;
```

## `vec_all_nle`

```rust
/// All Elements Not Less Than or Equal
#[target_feature(enable = "altivec")]
pub unsafe fn vec_all_nle(a: vector_float, b: vector_float) -> bool;
```

## `vec_any_nle`

```rust
/// Any Elements Not Less Than or Equal
#[target_feature(enable = "altivec")]
pub unsafe fn vec_any_nle(a: vector_float, b: vector_float) -> bool;
```

Source: [`altivec.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/powerpc/altivec.rs#L4554).
