# s390x multiply-add: `vec_madd`, `vec_msub`, `vec_nmadd`, `vec_nmsub`, `vec_meadd`, `vec_moadd`, `vec_mhadd` and `vec_mladd`

Vector facility intrinsics, `std::arch::s390x`. Nightly-only: `stdarch_s390x`.

## `vec_madd`

```rust
/// Vector Multiply Add
#[target_feature(enable = "vector-packed-decimal")]
pub unsafe fn vec_madd<T: VectorMadd>(a: T, b: T, c: T) -> T;
```

## `vec_msub`

```rust
/// Vector Multiply Add
#[target_feature(enable = "vector-packed-decimal")]
pub unsafe fn vec_msub<T: VectorMadd>(a: T, b: T, c: T) -> T;
```

## `vec_nmadd`

```rust
/// Vector Negative Multiply Add
#[target_feature(enable = "vector")]
pub unsafe fn vec_nmadd<T: VectorNmadd>(a: T, b: T, c: T) -> T;
```

## `vec_nmsub`

```rust
/// Vector Negative Multiply Subtract
#[target_feature(enable = "vector")]
pub unsafe fn vec_nmsub<T: VectorNmsub>(a: T, b: T, c: T) -> T;
```

## `vec_meadd`

```rust
/// Vector Multiply and Add Even
#[target_feature(enable = "vector-packed-decimal")]
pub unsafe fn vec_meadd<T: VectorMeadd>(a: T, b: T, c: T::Result) -> T::Result;
```

## `vec_moadd`

```rust
/// Vector Multiply and Add Odd
#[target_feature(enable = "vector-packed-decimal")]
pub unsafe fn vec_moadd<T: VectorMoadd>(a: T, b: T, c: T::Result) -> T::Result;
```

## `vec_mhadd`

```rust
/// Vector Multiply and Add High
#[target_feature(enable = "vector-packed-decimal")]
pub unsafe fn vec_mhadd<T: VectorMhadd>(a: T, b: T, c: T::Result) -> T::Result;
```

## `vec_mladd`

```rust
/// Vector Multiply and Add Low
#[target_feature(enable = "vector-packed-decimal")]
pub unsafe fn vec_mladd<T: VectorMladd>(a: T, b: T, c: T::Result) -> T::Result;
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/s390x/vector.rs#L5119).
