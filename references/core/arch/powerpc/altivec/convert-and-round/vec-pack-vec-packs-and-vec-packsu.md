# AltiVec packing: `vec_pack`, `vec_packs` and `vec_packsu`

AltiVec intrinsics, `std::arch::powerpc` and `powerpc64`. Nightly-only: `stdarch_powerpc`.

## `vec_pack`

```rust
/// Vector Pack
#[target_feature(enable = "altivec")]
pub unsafe fn vec_pack<T, U>(a: T, b: U) -> <T as VectorPack<U>>::Result
where
    T: VectorPack<U>,;
```

## `vec_packs`

```rust
/// Vector Pack Saturated
#[target_feature(enable = "altivec")]
pub unsafe fn vec_packs<T, U>(a: T, b: U) -> <T as VectorPacks<U>>::Result
where
    T: VectorPacks<U>,;
```

## `vec_packsu`

```rust
/// Vector Pack Saturated Unsigned
#[target_feature(enable = "altivec")]
pub unsafe fn vec_packsu<T, U>(a: T, b: U) -> <T as VectorPacksu<U>>::Result
where
    T: VectorPacksu<U>,;
```

Source: [`altivec.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/powerpc/altivec.rs#L3374).
