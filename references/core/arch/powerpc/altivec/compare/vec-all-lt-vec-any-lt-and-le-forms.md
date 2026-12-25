# AltiVec less-than predicates: `vec_all_lt`, `vec_any_lt`, `vec_all_le` and `vec_any_le`

AltiVec intrinsics, `std::arch::powerpc` and `powerpc64`. Nightly-only: `stdarch_powerpc`.

## `vec_all_lt`

```rust
/// Vector All Elements Less Than
#[target_feature(enable = "altivec")]
pub unsafe fn vec_all_lt<T, U>(a: U, b: T) -> <T as VectorAllGt<U>>::Result
where
    T: VectorAllGt<U>,;
```

## `vec_any_lt`

```rust
/// Vector Any Element Less Than
#[target_feature(enable = "altivec")]
pub unsafe fn vec_any_lt<T, U>(a: U, b: T) -> <T as VectorAnyGt<U>>::Result
where
    T: VectorAnyGt<U>,;
```

## `vec_all_le`

```rust
/// Vector All Elements Less Than or Equal
#[target_feature(enable = "altivec")]
pub unsafe fn vec_all_le<T, U>(a: U, b: T) -> <T as VectorAllGe<U>>::Result
where
    T: VectorAllGe<U>,;
```

## `vec_any_le`

```rust
/// Vector Any Element Less Than or Equal
#[target_feature(enable = "altivec")]
pub unsafe fn vec_any_le<T, U>(a: U, b: T) -> <T as VectorAnyGe<U>>::Result
where
    T: VectorAnyGe<U>,;
```

Source: [`altivec.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/powerpc/altivec.rs#L4464).
