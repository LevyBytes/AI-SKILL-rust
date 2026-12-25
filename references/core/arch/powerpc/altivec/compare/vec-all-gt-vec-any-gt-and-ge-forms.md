# AltiVec greater-than predicates: `vec_all_gt`, `vec_any_gt`, `vec_all_ge` and `vec_any_ge`

AltiVec intrinsics, `std::arch::powerpc` and `powerpc64`. Nightly-only: `stdarch_powerpc`.

## `vec_all_gt`

```rust
/// Vector All Elements Greater Than
#[target_feature(enable = "altivec")]
pub unsafe fn vec_all_gt<T, U>(a: T, b: U) -> <T as VectorAllGt<U>>::Result
where
    T: VectorAllGt<U>,;
```

## `vec_any_gt`

```rust
/// Vector Any Element Greater Than
#[target_feature(enable = "altivec")]
pub unsafe fn vec_any_gt<T, U>(a: T, b: U) -> <T as VectorAnyGt<U>>::Result
where
    T: VectorAnyGt<U>,;
```

## `vec_all_ge`

```rust
/// Vector All Elements Greater or Equal
#[target_feature(enable = "altivec")]
pub unsafe fn vec_all_ge<T, U>(a: T, b: U) -> <T as VectorAllGe<U>>::Result
where
    T: VectorAllGe<U>,;
```

## `vec_any_ge`

```rust
/// Vector Any Element Greater or Equal
#[target_feature(enable = "altivec")]
pub unsafe fn vec_any_ge<T, U>(a: T, b: U) -> <T as VectorAnyGe<U>>::Result
where
    T: VectorAnyGe<U>,;
```

Source: [`altivec.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/powerpc/altivec.rs#L4411).
