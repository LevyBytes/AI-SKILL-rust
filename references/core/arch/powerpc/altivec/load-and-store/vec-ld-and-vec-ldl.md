# AltiVec indexed load: `vec_ld` and `vec_ldl`

AltiVec intrinsics, `std::arch::powerpc` and `powerpc64`. Nightly-only: `stdarch_powerpc`.

## `vec_ld`

```rust
/// Vector Load Indexed.
#[target_feature(enable = "altivec")]
pub unsafe fn vec_ld<T>(off: isize, p: T) -> <T as VectorLd>::Result
where
    T: VectorLd,;
```

## `vec_ldl`

```rust
/// Vector Load Indexed Least Recently Used.
#[target_feature(enable = "altivec")]
pub unsafe fn vec_ldl<T>(off: isize, p: T) -> <T as VectorLd>::Result
where
    T: VectorLd,;
```

Source: [`altivec.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/powerpc/altivec.rs#L3602).
