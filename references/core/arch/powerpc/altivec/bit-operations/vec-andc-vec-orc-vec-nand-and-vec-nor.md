# AltiVec bitwise logic with a complement: `vec_andc`, `vec_orc`, `vec_nand` and `vec_nor`

AltiVec intrinsics, `std::arch::powerpc` and `powerpc64`. Nightly-only: `stdarch_powerpc`.

## `vec_andc`

```rust
/// Vector andc.
#[target_feature(enable = "altivec")]
pub unsafe fn vec_andc<T, U>(a: T, b: U) -> <T as VectorAndc<U>>::Result
where
    T: VectorAndc<U>,;
```

## `vec_orc`

```rust
/// Vector OR with Complement
///
/// ## Purpose
/// Performs a bitwise OR of the first vector with the bitwise-complemented second vector.
///
/// ## Result value
/// r is the bitwise OR of a and the bitwise complement of b.
#[target_feature(enable = "altivec")]
pub unsafe fn vec_orc<T, U>(a: T, b: U) -> <T as VectorOrc<U>>::Result
where
    T: VectorOrc<U>,;
```

## `vec_nand`

```rust
/// Vector NAND
///
/// ## Purpose
/// Performs a bitwise NAND of two vectors.
///
/// ## Result value
/// r is the bitwise NAND of a and b.
#[target_feature(enable = "altivec")]
pub unsafe fn vec_nand<T, U>(a: T, b: U) -> <T as VectorNand<U>>::Result
where
    T: VectorNand<U>,;
```

## `vec_nor`

```rust
/// Vector nor.
#[target_feature(enable = "altivec")]
pub unsafe fn vec_nor<T, U>(a: T, b: U) -> <T as VectorNor<U>>::Result
where
    T: VectorNor<U>,;
```

Source: [`altivec.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/powerpc/altivec.rs#L3843).
