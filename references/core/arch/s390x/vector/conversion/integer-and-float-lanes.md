# s390x number conversion: `vec_float`, `vec_double`, `vec_signed`, `vec_unsigned`, `vec_doublee` and `vec_floate`

Vector facility intrinsics, `std::arch::s390x`. Nightly-only: `stdarch_s390x`.

## `vec_float`

```rust
/// Vector Convert from int to float
#[target_feature(enable = "vector")]
pub unsafe fn vec_float(a: impl VectorFloat) -> vector_float;
```

## `vec_double`

```rust
/// Vector Convert from long long to double
#[target_feature(enable = "vector")]
pub unsafe fn vec_double(a: impl VectorDouble) -> vector_double;
```

## `vec_signed`

```rust
/// Vector Convert floating point to signed
#[target_feature(enable = "vector")]
pub unsafe fn vec_signed<T: VectorSigned>(a: T) -> T::Result;
```

## `vec_unsigned`

```rust
/// Vector Convert floating point to unsigned
#[target_feature(enable = "vector")]
pub unsafe fn vec_unsigned<T: VectorUnsigned>(a: T) -> T::Result;
```

## `vec_doublee`

```rust
/// Vector Convert from float (even elements) to double
#[target_feature(enable = "vector-enhancements-1")]
pub unsafe fn vec_doublee(a: vector_float) -> vector_double;
```

## `vec_floate`

```rust
/// Vector Convert from double to float (even elements)
#[target_feature(enable = "vector-enhancements-1")]
pub unsafe fn vec_floate(a: vector_double) -> vector_float;
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/s390x/vector.rs#L5424).
