# AltiVec subtraction: `vec_sub`, `vec_subs` and `vec_subc`

AltiVec intrinsics, `std::arch::powerpc` and `powerpc64`. Nightly-only: `stdarch_powerpc`.

## `vec_sub`

```rust
/// Vector sub.
#[target_feature(enable = "altivec")]
pub unsafe fn vec_sub<T, U>(a: T, b: U) -> <T as VectorSub<U>>::Result
where
    T: VectorSub<U>,;
```

## `vec_subs`

```rust
/// Vector subs.
#[target_feature(enable = "altivec")]
pub unsafe fn vec_subs<T, U>(a: T, b: U) -> <T as VectorSubs<U>>::Result
where
    T: VectorSubs<U>,;
```

## `vec_subc`

```rust
/// Vector Subtract Carryout
///
/// ## Purpose
/// Returns a vector wherein each element contains the carry produced by subtracting the
/// corresponding elements of the two source vectors.
///
/// ## Result value
/// The value of each element of r is the complement of the carry produced by subtract- ing the
/// value of the corresponding element of b from the value of the corresponding element of a. The
/// value is 0 if a borrow occurred, or 1 if no borrow occurred.
#[target_feature(enable = "altivec")]
pub unsafe fn vec_subc<T, U>(a: T, b: U) -> <T as VectorSubc<U>>::Result
where
    T: VectorSubc<U>,;
```

Source: [`altivec.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/powerpc/altivec.rs#L4041).
