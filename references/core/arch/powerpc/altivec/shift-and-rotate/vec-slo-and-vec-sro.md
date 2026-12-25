# AltiVec shifts by octets: `vec_slo` and `vec_sro`

AltiVec intrinsics, `std::arch::powerpc` and `powerpc64`. Nightly-only: `stdarch_powerpc`.

## `vec_slo`

```rust
/// Vector Shift Left by Octets
///
/// ## Endian considerations
/// This intrinsic is not endian-neutral, so uses of vec_slo in big-endian code must be rewritten
/// for little-endian targets. The shift count is in element 15 of b for big-endian, but in element
/// 0 of b for little-endian.
#[target_feature(enable = "altivec")]
pub unsafe fn vec_slo<T, U>(a: T, b: U) -> <T as VectorSlo<U>>::Result
where
    T: VectorSlo<U>,;
```

## `vec_sro`

```rust
/// Vector Shift Right by Octets
///
/// ## Endian considerations
/// This intrinsic is not endian-neutral, so uses of vec_sro in big-endian code must be rewritten
/// for little-endian targets. The shift count is in element 15 of b for big-endian, but in element
/// 0 of b for little-endian.
#[target_feature(enable = "altivec")]
pub unsafe fn vec_sro<T, U>(a: T, b: U) -> <T as VectorSro<U>>::Result
where
    T: VectorSro<U>,;
```

Source: [`altivec.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/powerpc/altivec.rs#L3539).
