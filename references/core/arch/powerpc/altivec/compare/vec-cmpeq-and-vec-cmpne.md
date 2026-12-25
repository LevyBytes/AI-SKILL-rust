# AltiVec equality masks: `vec_cmpeq` and `vec_cmpne`

AltiVec intrinsics, `std::arch::powerpc` and `powerpc64`. Nightly-only: `stdarch_powerpc`.

## `vec_cmpeq`

```rust
/// Vector cmpeq.
#[target_feature(enable = "altivec")]
pub unsafe fn vec_cmpeq<T, U>(a: T, b: U) -> <T as VectorCmpEq<U>>::Result
where
    T: VectorCmpEq<U>,;
```

## `vec_cmpne`

```rust
/// Vector Compare Not Equal
///
/// ## Result value
/// For each element of r, the value of each bit is 1 if the corresponding elements
/// of a and b are not equal. Otherwise, the value of each bit is 0.
#[target_feature(enable = "altivec")]
pub unsafe fn vec_cmpne<T, U>(a: T, b: U) -> <T as VectorCmpNe<U>>::Result
where
    T: VectorCmpNe<U>,;
```

Source: [`altivec.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/powerpc/altivec.rs#L3790).
