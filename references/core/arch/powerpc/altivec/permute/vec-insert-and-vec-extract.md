# AltiVec access to one element: `vec_insert` and `vec_extract`

AltiVec intrinsics, `std::arch::powerpc` and `powerpc64`. Nightly-only: `stdarch_powerpc`.

## `vec_insert`

```rust
/// Vector Insert
///
/// ## Purpose
/// Returns a copy of vector b with element c replaced by the value of a.
///
/// ## Result value
/// r contains a copy of vector b with element c replaced by the value of a.
/// This function uses modular arithmetic on c to determine the element number.
/// For example, if c is out of range, the compiler uses c modulo the number of
/// elements in the vector to determine the element position.
#[target_feature(enable = "altivec")]
pub unsafe fn vec_insert<T, const IDX: u32>(a: T, b: <T as VectorInsert>::Scalar) -> T
where
    T: VectorInsert,;
```

## `vec_extract`

```rust
/// Vector Extract
///
/// ## Purpose
/// Returns the value of the bth element of vector a.
///
/// ## Result value
/// The value of each element of r is the element of a at position b modulo the number of
/// elements of a.
#[target_feature(enable = "altivec")]
pub unsafe fn vec_extract<T, const IDX: u32>(a: T) -> <T as VectorExtract>::Scalar
where
    T: VectorExtract,;
```

Source: [`altivec.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/powerpc/altivec.rs#L3323).
