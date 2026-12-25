# s390x bitwise logic: `vec_and`, `vec_or`, `vec_xor`, `vec_nand`, `vec_nor`, `vec_eqv`, `vec_andc`, `vec_orc` and `vec_sel`

Vector facility intrinsics, `std::arch::s390x`. Nightly-only: `stdarch_s390x`.

## `vec_and`

```rust
/// Vector AND
#[target_feature(enable = "vector")]
pub unsafe fn vec_and<T: VectorAnd<U>, U>(a: T, b: U) -> T::Result;
```

## `vec_or`

```rust
/// Vector OR
#[target_feature(enable = "vector")]
pub unsafe fn vec_or<T: VectorOr<U>, U>(a: T, b: U) -> T::Result;
```

## `vec_xor`

```rust
/// Vector XOR
#[target_feature(enable = "vector")]
pub unsafe fn vec_xor<T: VectorXor<U>, U>(a: T, b: U) -> T::Result;
```

## `vec_nand`

```rust
/// Vector NAND
#[target_feature(enable = "vector")]
pub unsafe fn vec_nand<T: VectorNand<U>, U>(a: T, b: U) -> T::Result;
```

## `vec_nor`

```rust
/// Vector NOR
#[target_feature(enable = "vector")]
pub unsafe fn vec_nor<T: VectorNor<U>, U>(a: T, b: U) -> T::Result;
```

## `vec_eqv`

```rust
/// Vector XNOR
#[target_feature(enable = "vector")]
pub unsafe fn vec_eqv<T: VectorEqv<U>, U>(a: T, b: U) -> T::Result;
```

## `vec_andc`

```rust
/// Vector ANDC
#[target_feature(enable = "vector")]
pub unsafe fn vec_andc<T: VectorAndc<U>, U>(a: T, b: U) -> T::Result;
```

## `vec_orc`

```rust
/// Vector OR with Complement
///
/// ## Purpose
/// Performs a bitwise OR of the first vector with the bitwise-complemented second vector.
///
/// ## Result value
/// r is the bitwise OR of a and the bitwise complement of b.
#[target_feature(enable = "vector")]
pub unsafe fn vec_orc<T: VectorOrc<U>, U>(a: T, b: U) -> T::Result;
```

## `vec_sel`

```rust
/// Vector Select
#[target_feature(enable = "vector")]
pub unsafe fn vec_sel<T: VectorSel<U>, U>(a: T, b: T, c: U) -> T;
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/s390x/vector.rs#L4284).
