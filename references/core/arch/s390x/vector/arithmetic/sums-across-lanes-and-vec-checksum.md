# s390x sums over a vector: `vec_sum4`, `vec_sum2`, `vec_sum_u128` and `vec_checksum`

Vector facility intrinsics, `std::arch::s390x`. Nightly-only: `stdarch_s390x`.

## `vec_sum4`

```rust
/// Vector Sum Across Word
///
/// Returns a vector containing the results of performing a sum across all the elements in each of the word of vector a,
/// and the rightmost sub-element of the corresponding word of b.
#[target_feature(enable = "vector")]
pub unsafe fn vec_sum4<T: VectorSum4>(a: T, b: T) -> vector_unsigned_int;
```

## `vec_sum2`

```rust
/// Vector Sum Across Doubleword
///
/// Returns a vector containing the results of performing a sum across all the elements in each of the doubleword of vector a,
/// and the rightmost sub-element of the corresponding doubleword of b.
#[target_feature(enable = "vector")]
pub unsafe fn vec_sum2<T: VectorSum2>(a: T, b: T) -> vector_unsigned_long_long;
```

## `vec_sum_u128`

```rust
/// Vector Sum Across Quadword
///
/// Returns a vector containing the results of performing a sum across all the elements in each of the quadword of vector a,
/// and the rightmost word or doubleword element of the b. The result is an unsigned 128-bit integer.
#[target_feature(enable = "vector")]
pub unsafe fn vec_sum_u128<T: VectorSumU128>(a: T, b: T) -> vector_unsigned_char;
```

## `vec_checksum`

```rust
/// Vector Checksum
#[target_feature(enable = "vector")]
pub unsafe fn vec_checksum(
    a: vector_unsigned_int,
    b: vector_unsigned_int,
) -> vector_unsigned_int;
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/s390x/vector.rs#L4760).
