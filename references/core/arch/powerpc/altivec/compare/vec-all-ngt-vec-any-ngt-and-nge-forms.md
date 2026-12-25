# AltiVec not-greater-than predicates: `vec_all_ngt`, `vec_any_ngt`, `vec_all_nge` and `vec_any_nge`

AltiVec intrinsics, `std::arch::powerpc` and `powerpc64`. Nightly-only: `stdarch_powerpc`.

## `vec_all_ngt`

```rust
/// All Elements Not Greater Than
#[target_feature(enable = "altivec")]
pub unsafe fn vec_all_ngt(a: vector_float, b: vector_float) -> bool;
```

## `vec_any_ngt`

```rust
/// Any Elements Not Greater Than
#[target_feature(enable = "altivec")]
pub unsafe fn vec_any_ngt(a: vector_float, b: vector_float) -> bool;
```

## `vec_all_nge`

```rust
/// All Elements Not Greater Than or Equal
#[target_feature(enable = "altivec")]
pub unsafe fn vec_all_nge(a: vector_float, b: vector_float) -> bool;
```

## `vec_any_nge`

```rust
/// Any Elements Not Greater Than or Equal
#[target_feature(enable = "altivec")]
pub unsafe fn vec_any_nge(a: vector_float, b: vector_float) -> bool;
```

Source: [`altivec.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/powerpc/altivec.rs#L4536).
