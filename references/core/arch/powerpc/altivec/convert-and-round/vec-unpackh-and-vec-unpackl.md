# AltiVec unpacking: `vec_unpackh` and `vec_unpackl`

AltiVec intrinsics, `std::arch::powerpc` and `powerpc64`. Nightly-only: `stdarch_powerpc`.

## `vec_unpackh`

```rust
/// Vector Unpack High
#[target_feature(enable = "altivec")]
pub unsafe fn vec_unpackh<T>(a: T) -> <T as VectorUnpackh>::Result
where
    T: VectorUnpackh,;
```

## `vec_unpackl`

```rust
/// Vector Unpack Low
#[target_feature(enable = "altivec")]
pub unsafe fn vec_unpackl<T>(a: T) -> <T as VectorUnpackl>::Result
where
    T: VectorUnpackl,;
```

Source: [`altivec.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/powerpc/altivec.rs#L3407).
