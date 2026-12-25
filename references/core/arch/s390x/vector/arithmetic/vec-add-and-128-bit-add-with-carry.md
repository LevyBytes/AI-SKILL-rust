# s390x addition: `vec_add`, `vec_add_u128`, `vec_addc_u128`, `vec_adde_u128` and `vec_addec_u128`

Vector facility intrinsics, `std::arch::s390x`. Nightly-only: `stdarch_s390x`.

## `vec_add`

```rust
/// Vector Add
#[target_feature(enable = "vector")]
pub unsafe fn vec_add<T: VectorAdd<U>, U>(a: T, b: U) -> T::Result;
```

## `vec_add_u128`

```rust
/// Vector Addition unsigned 128-bits
///
/// Adds unsigned quadword values.
///
/// This function operates on the vectors as 128-bit unsigned integers. It returns low 128 bits of a + b.
#[target_feature(enable = "vector")]
pub unsafe fn vec_add_u128(
    a: vector_unsigned_char,
    b: vector_unsigned_char,
) -> vector_unsigned_char;
```

## `vec_addc_u128`

```rust
/// Vector Add Compute Carryout unsigned 128-bits
#[target_feature(enable = "vector")]
pub unsafe fn vec_addc_u128(
    a: vector_unsigned_char,
    b: vector_unsigned_char,
) -> vector_unsigned_char;
```

## `vec_adde_u128`

```rust
/// Vector Add With Carry unsigned 128-bits
#[target_feature(enable = "vector")]
pub unsafe fn vec_adde_u128(
    a: vector_unsigned_char,
    b: vector_unsigned_char,
    c: vector_unsigned_char,
) -> vector_unsigned_char;
```

## `vec_addec_u128`

```rust
/// Vector Add With Carry Compute Carry unsigned 128-bits
#[target_feature(enable = "vector")]
pub unsafe fn vec_addec_u128(
    a: vector_unsigned_char,
    b: vector_unsigned_char,
    c: vector_unsigned_char,
) -> vector_unsigned_char;
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/s390x/vector.rs#L4156).
