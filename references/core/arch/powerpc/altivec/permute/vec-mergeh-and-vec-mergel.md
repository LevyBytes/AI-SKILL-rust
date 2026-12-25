# AltiVec merge of high or low halves: `vec_mergeh` and `vec_mergel`

AltiVec intrinsics, `std::arch::powerpc` and `powerpc64`. Nightly-only: `stdarch_powerpc`.

## `vec_mergeh`

```rust
/// Vector Merge High
#[target_feature(enable = "altivec")]
pub unsafe fn vec_mergeh<T, U>(a: T, b: U) -> <T as VectorMergeh<U>>::Result
where
    T: VectorMergeh<U>,;
```

## `vec_mergel`

```rust
/// Vector Merge Low
#[target_feature(enable = "altivec")]
pub unsafe fn vec_mergel<T, U>(a: T, b: U) -> <T as VectorMergel<U>>::Result
where
    T: VectorMergel<U>,;
```

Source: [`altivec.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/powerpc/altivec.rs#L3363).
