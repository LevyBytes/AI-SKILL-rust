# s390x reordering: `vec_perm`, `vec_mergeh`, `vec_mergel`, `vec_reve` and `vec_revb`

Vector facility intrinsics, `std::arch::s390x`. Nightly-only: `stdarch_s390x`.

## `vec_perm`

```rust
/// Vector Permute
///
/// Returns a vector that contains some elements of two vectors, in the order specified by a third vector.
/// Each byte of the result is selected by using the least significant 5 bits of the corresponding byte of c as an index into the concatenated bytes of a and b.
/// Note: The vector generate mask built-in function [`vec_genmask`] could help generate the mask c.
#[target_feature(enable = "vector")]
pub unsafe fn vec_perm<T: VectorPerm>(a: T, b: T, c: vector_unsigned_char) -> T;
```

## `vec_mergeh`

```rust
/// Vector Merge High
///
/// Merges the most significant ("high") halves of two vectors.
#[target_feature(enable = "vector")]
pub unsafe fn vec_mergeh<T: VectorMergeh>(a: T, b: T) -> T;
```

## `vec_mergel`

```rust
/// Vector Merge Low
///
/// Merges the least significant ("low") halves of two vectors.
#[target_feature(enable = "vector")]
pub unsafe fn vec_mergel<T: VectorMergel>(a: T, b: T) -> T;
```

## `vec_reve`

```rust
/// Vector Reverse Elements
///
/// Returns a vector with the elements of the input vector in reversed order.
#[target_feature(enable = "vector")]
pub unsafe fn vec_reve<T: VectorReve>(a: T) -> T;
```

## `vec_revb`

```rust
/// Vector Byte Reverse
///
/// Returns a vector where each vector element contains the corresponding byte-reversed vector element of the input vector.
#[target_feature(enable = "vector")]
pub unsafe fn vec_revb<T: VectorRevb>(a: T) -> T;
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/s390x/vector.rs#L4727).
