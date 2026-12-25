# s390x rounding to nearest and in the current mode: `vec_round`, `vec_rint` and `vec_roundc`

Vector facility intrinsics, `std::arch::s390x`. Nightly-only: `stdarch_s390x`.

## `vec_round`

```rust
/// Vector Round
///
/// Returns a vector containing the rounded values to the nearest representable floating-point integer,
/// using IEEE round-to-nearest rounding, of the corresponding elements of the given vector
#[target_feature(enable = "vector")]
pub unsafe fn vec_round<T: VectorRound>(a: T) -> T;
```

## `vec_rint`

```rust
/// Vector Round to Integer
///
/// Returns a vector by using the current rounding mode to round every floating-point element in the given vector to integer.
#[target_feature(enable = "vector")]
pub unsafe fn vec_rint<T: VectorRint>(a: T) -> T;
```

## `vec_roundc`

```rust
/// Vector Round to Current
///
/// Returns a vector by using the current rounding mode to round every
/// floating-point element in the given vector to integer.
#[target_feature(enable = "vector")]
pub unsafe fn vec_roundc<T: VectorRoundc>(a: T) -> T;
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/s390x/vector.rs#L4384).
