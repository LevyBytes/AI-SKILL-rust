# AltiVec lane shifts: `vec_sl`, `vec_sr` and `vec_sra`

AltiVec intrinsics, `std::arch::powerpc` and `powerpc64`. Nightly-only: `stdarch_powerpc`.

## `vec_sl`

```rust
/// Vector Shift Left
#[target_feature(enable = "altivec")]
pub unsafe fn vec_sl<T, U>(a: T, b: U) -> <T as VectorSl<U>>::Result
where
    T: VectorSl<U>,;
```

## `vec_sr`

```rust
/// Vector Shift Right
#[target_feature(enable = "altivec")]
pub unsafe fn vec_sr<T, U>(a: T, b: U) -> <T as VectorSr<U>>::Result
where
    T: VectorSr<U>,;
```

## `vec_sra`

```rust
/// Vector Shift Right Algebraic
#[target_feature(enable = "altivec")]
pub unsafe fn vec_sra<T, U>(a: T, b: U) -> <T as VectorSra<U>>::Result
where
    T: VectorSra<U>,;
```

Source: [`altivec.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/powerpc/altivec.rs#L3429).
