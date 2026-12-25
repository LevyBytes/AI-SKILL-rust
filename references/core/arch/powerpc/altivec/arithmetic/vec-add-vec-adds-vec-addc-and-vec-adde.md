# AltiVec addition: `vec_add`, `vec_adds`, `vec_addc` and `vec_adde`

AltiVec intrinsics, `std::arch::powerpc` and `powerpc64`. Nightly-only: `stdarch_powerpc`.

## `vec_add`

```rust
/// Vector add.
#[target_feature(enable = "altivec")]
pub unsafe fn vec_add<T, U>(a: T, b: U) -> <T as VectorAdd<U>>::Result
where
    T: VectorAdd<U>,;
```

## `vec_adds`

```rust
/// Vector adds.
#[target_feature(enable = "altivec")]
pub unsafe fn vec_adds<T, U>(a: T, b: U) -> <T as VectorAdds<U>>::Result
where
    T: VectorAdds<U>,;
```

## `vec_addc`

```rust
/// Vector addc.
#[target_feature(enable = "altivec")]
pub unsafe fn vec_addc(
    a: vector_unsigned_int,
    b: vector_unsigned_int,
) -> vector_unsigned_int;
```

## `vec_adde`

```rust
/// Vector Add Extended
///
/// ## Result value
/// The value of each element of r is produced by adding the corresponding elements of
/// a and b with a carry specified in the corresponding element of c (1 if there is a carry, 0
/// otherwise).
#[target_feature(enable = "altivec")]
pub unsafe fn vec_adde<T>(a: T, b: T, c: T) -> T
where
    T: VectorAdde,;
```

Source: [`altivec.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/powerpc/altivec.rs#L4122).
