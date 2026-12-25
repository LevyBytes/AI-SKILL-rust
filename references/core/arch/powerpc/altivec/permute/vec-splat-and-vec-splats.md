# AltiVec broadcast: `vec_splat` and `vec_splats`

AltiVec intrinsics, `std::arch::powerpc` and `powerpc64`. Nightly-only: `stdarch_powerpc`.

## `vec_splat`

```rust
/// Vector Splat
#[target_feature(enable = "altivec")]
pub unsafe fn vec_splat<T, const IMM: u32>(a: T) -> T
where
    T: VectorSplat,;
```

## `vec_splats`

```rust
/// Vector splats.
#[target_feature(enable = "altivec")]
pub unsafe fn vec_splats<T>(a: T) -> <T as VectorSplats>::Result
where
    T: VectorSplats,;
```

Source: [`altivec.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/powerpc/altivec.rs#L4012).
