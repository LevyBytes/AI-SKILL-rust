# s390x bit inspection: `vec_cntlz`, `vec_cnttz`, `vec_popcnt`, `vec_test_mask` and `vec_bperm_u128`

Vector facility intrinsics, `std::arch::s390x`. Nightly-only: `stdarch_s390x`.

## `vec_cntlz`

```rust
/// Vector Count Leading Zeros
#[target_feature(enable = "vector")]
pub unsafe fn vec_cntlz<T: CountBits>(a: T) -> T::Result;
```

## `vec_cnttz`

```rust
/// Vector Count Trailing Zeros
#[target_feature(enable = "vector")]
pub unsafe fn vec_cnttz<T: CountBits>(a: T) -> T::Result;
```

## `vec_popcnt`

```rust
/// Vector Population Count
///
/// Computes the population count (number of set bits) in each element of the input.
#[target_feature(enable = "vector")]
pub unsafe fn vec_popcnt<T: CountBits>(a: T) -> T::Result;
```

## `vec_test_mask`

```rust
/// Vector Test under Mask
#[target_feature(enable = "vector")]
pub unsafe fn vec_test_mask<T: VectorTestMask>(a: T, b: T::Mask) -> i32;
```

## `vec_bperm_u128`

```rust
/// Vector Bit Permute
#[target_feature(enable = "vector-enhancements-1")]
pub unsafe fn vec_bperm_u128(
    a: vector_unsigned_char,
    b: vector_unsigned_char,
) -> vector_unsigned_long_long;
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/s390x/vector.rs#L4186).
