# AltiVec ordering masks: `vec_cmplt`, `vec_cmple`, `vec_cmpgt` and `vec_cmpge`

AltiVec intrinsics, `std::arch::powerpc` and `powerpc64`. Nightly-only: `stdarch_powerpc`.

## `vec_cmplt`

```rust
/// Vector cmplt.
#[target_feature(enable = "altivec")]
pub unsafe fn vec_cmplt<T, U>(a: U, b: T) -> <T as VectorCmpGt<U>>::Result
where
    T: VectorCmpGt<U>,;
```

## `vec_cmple`

```rust
/// Vector cmple.
#[target_feature(enable = "altivec")]
pub unsafe fn vec_cmple(a: vector_float, b: vector_float) -> vector_bool_int;
```

## `vec_cmpgt`

```rust
/// Vector cmpgt.
#[target_feature(enable = "altivec")]
pub unsafe fn vec_cmpgt<T, U>(a: T, b: U) -> <T as VectorCmpGt<U>>::Result
where
    T: VectorCmpGt<U>,;
```

## `vec_cmpge`

```rust
/// Vector cmpge.
#[target_feature(enable = "altivec")]
pub unsafe fn vec_cmpge(a: vector_float, b: vector_float) -> vector_bool_int;
```

Source: [`altivec.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/powerpc/altivec.rs#L3752).
