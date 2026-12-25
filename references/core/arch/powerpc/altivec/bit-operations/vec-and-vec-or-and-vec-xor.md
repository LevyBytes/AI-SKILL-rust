# AltiVec bitwise and, or and exclusive or: `vec_and`, `vec_or` and `vec_xor`

AltiVec intrinsics, `std::arch::powerpc` and `powerpc64`. Nightly-only: `stdarch_powerpc`.

## `vec_and`

```rust
/// Vector and.
#[target_feature(enable = "altivec")]
pub unsafe fn vec_and<T, U>(a: T, b: U) -> <T as VectorAnd<U>>::Result
where
    T: VectorAnd<U>,;
```

## `vec_or`

```rust
/// Vector or.
#[target_feature(enable = "altivec")]
pub unsafe fn vec_or<T, U>(a: T, b: U) -> <T as VectorOr<U>>::Result
where
    T: VectorOr<U>,;
```

## `vec_xor`

```rust
/// Vector xor.
#[target_feature(enable = "altivec")]
pub unsafe fn vec_xor<T, U>(a: T, b: U) -> <T as VectorXor<U>>::Result
where
    T: VectorXor<U>,;
```

Source: [`altivec.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/powerpc/altivec.rs#L3871).
