# AltiVec multiply-add and sums: `vec_madd`, `vec_nmsub`, `vec_mladd`, `vec_madds`, `vec_mradds`, `vec_msum`, `vec_msums`, `vec_sum4s` and `vec_sum2s`

AltiVec intrinsics, `std::arch::powerpc` and `powerpc64`. Nightly-only: `stdarch_powerpc`.

## `vec_madd`

```rust
/// Vector Multiply Add
#[target_feature(enable = "altivec")]
pub unsafe fn vec_madd(a: vector_float, b: vector_float, c: vector_float) -> vector_float;
```

## `vec_nmsub`

```rust
/// Vector Negative Multiply Subtract
#[target_feature(enable = "altivec")]
pub unsafe fn vec_nmsub(a: vector_float, b: vector_float, c: vector_float) -> vector_float;
```

## `vec_mladd`

```rust
/// Vector Multiply Low and Add Unsigned Half Word
#[target_feature(enable = "altivec")]
pub unsafe fn vec_mladd<T, U>(a: T, b: U, c: U) -> <T as VectorMladd<U>>::Result
where
    T: VectorMladd<U>,;
```

## `vec_madds`

```rust
/// Vector Multiply Add Saturated
#[target_feature(enable = "altivec")]
pub unsafe fn vec_madds(
    a: vector_signed_short,
    b: vector_signed_short,
    c: vector_signed_short,
) -> vector_signed_short;
```

## `vec_mradds`

```rust
/// Vector Multiply Round and Add Saturated
#[target_feature(enable = "altivec")]
pub unsafe fn vec_mradds(
    a: vector_signed_short,
    b: vector_signed_short,
    c: vector_signed_short,
) -> vector_signed_short;
```

## `vec_msum`

```rust
/// Vector Multiply Sum
#[target_feature(enable = "altivec")]
pub unsafe fn vec_msum<T, B, U>(a: T, b: B, c: U) -> U
where
    T: VectorMsum<B, U>,;
```

## `vec_msums`

```rust
/// Vector Multiply Sum Saturated
#[target_feature(enable = "altivec")]
pub unsafe fn vec_msums<T, U>(a: T, b: T, c: U) -> U
where
    T: VectorMsums<U>,;
```

## `vec_sum4s`

```rust
/// Vector Sum Across Partial (1/4) Saturated
#[target_feature(enable = "altivec")]
pub unsafe fn vec_sum4s<T, U>(a: T, b: U) -> U
where
    T: VectorSum4s<U>,;
```

## `vec_sum2s`

```rust
/// Vector Sum Across Partial (1/2) Saturated
#[target_feature(enable = "altivec")]
pub unsafe fn vec_sum2s(a: vector_signed_int, b: vector_signed_int) -> vector_signed_int;
```

Source: [`altivec.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/powerpc/altivec.rs#L4321).
