# s390x whole-vector shifts: `vec_sll`, `vec_srl`, `vec_sral`, `vec_slb`, `vec_srb` and `vec_srab`

Vector facility intrinsics, `std::arch::s390x`. Nightly-only: `stdarch_s390x`.

## `vec_sll`

```rust
/// Vector Shift Left
///
/// Performs a left shift for a vector by a given number of bits. Each element of the result is obtained by shifting the corresponding
/// element of a left by the number of bits specified by the last 3 bits of every byte of b. The bits that are shifted out are replaced by zeros.
#[target_feature(enable = "vector")]
pub unsafe fn vec_sll<T>(a: T, b: vector_unsigned_char) -> T
where
    T: VectorSll<vector_unsigned_char, Result = T>,;
```

## `vec_srl`

```rust
/// Vector Shift Right
///
/// Performs a right shift for a vector by a given number of bits. Each element of the result is obtained by shifting the corresponding
/// element of a right by the number of bits specified by the last 3 bits of every byte of b. The bits that are shifted out are replaced by zeros.
#[target_feature(enable = "vector")]
pub unsafe fn vec_srl<T>(a: T, b: vector_unsigned_char) -> T
where
    T: VectorSrl<vector_unsigned_char, Result = T>,;
```

## `vec_sral`

```rust
/// Vector Shift Right Arithmetic
///
/// Performs an algebraic right shift for a vector by a given number of bits. Each element of the result is obtained by shifting the corresponding
/// element of a right by the number of bits specified by the last 3 bits of every byte of b. The bits that are shifted out are replaced by copies of
/// the most significant bit of the element of a.
#[target_feature(enable = "vector")]
pub unsafe fn vec_sral<T>(a: T, b: vector_unsigned_char) -> T
where
    T: VectorSral<vector_unsigned_char, Result = T>,;
```

## `vec_slb`

```rust
/// Vector Shift Left by Byte
#[target_feature(enable = "vector")]
pub unsafe fn vec_slb<T: VectorSlb<U>, U>(a: T, b: U) -> T::Result;
```

## `vec_srb`

```rust
/// Vector Shift Right by Byte
#[target_feature(enable = "vector")]
pub unsafe fn vec_srb<T: VectorSrb<U>, U>(a: T, b: U) -> T::Result;
```

## `vec_srab`

```rust
/// Vector Shift Right Algebraic by Byte
#[target_feature(enable = "vector")]
pub unsafe fn vec_srab<T: VectorSrab<U>, U>(a: T, b: U) -> T::Result;
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/s390x/vector.rs#L4528).
