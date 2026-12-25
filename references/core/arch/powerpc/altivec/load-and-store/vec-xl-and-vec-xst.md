# VSX unaligned load and store: `vec_xl` and `vec_xst`

AltiVec intrinsics, `std::arch::powerpc` and `powerpc64`. Nightly-only: `stdarch_powerpc`.

## `vec_xl`

```rust
/// VSX Unaligned Load
#[target_feature(enable = "altivec")]
pub unsafe fn vec_xl<T>(off: isize, p: T) -> <T as VectorXl>::Result
where
    T: VectorXl,;
```

## `vec_xst`

```rust
/// VSX Unaligned Store
#[target_feature(enable = "altivec")]
pub unsafe fn vec_xst<T>(v: T, off: isize, p: <T as VectorXst>::Out)
where
    T: VectorXst,;
```

Source: [`altivec.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/powerpc/altivec.rs#L3705).
