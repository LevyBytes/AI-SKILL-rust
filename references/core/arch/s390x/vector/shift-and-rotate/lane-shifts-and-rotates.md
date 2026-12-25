# s390x lane shifts and rotates: `vec_sl`, `vec_sr`, `vec_sra`, `vec_rl` and `vec_rli`

Vector facility intrinsics, `std::arch::s390x`. Nightly-only: `stdarch_s390x`.

## `vec_sl`

```rust
/// Vector Shift Left
#[target_feature(enable = "vector")]
pub unsafe fn vec_sl<T: VectorSl<U>, U>(a: T, b: U) -> T::Result;
```

## `vec_sr`

```rust
/// Vector Shift Right
#[target_feature(enable = "vector")]
pub unsafe fn vec_sr<T: VectorSr<U>, U>(a: T, b: U) -> T::Result;
```

## `vec_sra`

```rust
/// Vector Shift Right Algebraic
#[target_feature(enable = "vector")]
pub unsafe fn vec_sra<T: VectorSra<U>, U>(a: T, b: U) -> T::Result;
```

## `vec_rl`

```rust
/// Vector Element Rotate Left
#[target_feature(enable = "vector")]
pub unsafe fn vec_rl<T: VectorRl<U>, U>(a: T, b: U) -> T::Result;
```

## `vec_rli`

```rust
/// Vector Element Rotate Left Immediate
///
/// Rotates each element of a vector left by a given number of bits. Each element of the result is obtained by rotating the corresponding element
/// of a left by the number of bits specified by b, modulo the number of bits in the element.
#[target_feature(enable = "vector")]
pub unsafe fn vec_rli<T: VectorRli>(a: T, bits: c_ulong) -> T;
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/s390x/vector.rs#L4469).
