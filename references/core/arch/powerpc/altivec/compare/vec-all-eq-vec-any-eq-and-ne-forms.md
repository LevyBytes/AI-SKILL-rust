# AltiVec equality predicates: `vec_all_eq`, `vec_any_eq`, `vec_all_ne` and `vec_any_ne`

AltiVec intrinsics, `std::arch::powerpc` and `powerpc64`. Nightly-only: `stdarch_powerpc`.

## `vec_all_eq`

```rust
/// Vector All Elements Equal
#[target_feature(enable = "altivec")]
pub unsafe fn vec_all_eq<T, U>(a: T, b: U) -> <T as VectorAllEq<U>>::Result
where
    T: VectorAllEq<U>,;
```

## `vec_any_eq`

```rust
/// Vector All Elements Equal
#[target_feature(enable = "altivec")]
pub unsafe fn vec_any_eq<T, U>(a: T, b: U) -> <T as VectorAnyEq<U>>::Result
where
    T: VectorAnyEq<U>,;
```

## `vec_all_ne`

```rust
/// Vector All Elements Not Equal
#[target_feature(enable = "altivec")]
pub unsafe fn vec_all_ne<T, U>(a: T, b: U) -> <T as VectorAllNe<U>>::Result
where
    T: VectorAllNe<U>,;
```

## `vec_any_ne`

```rust
/// Vector Any Elements Not Equal
#[target_feature(enable = "altivec")]
pub unsafe fn vec_any_ne<T, U>(a: T, b: U) -> <T as VectorAnyNe<U>>::Result
where
    T: VectorAnyNe<U>,;
```

Source: [`altivec.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/powerpc/altivec.rs#L4367).
