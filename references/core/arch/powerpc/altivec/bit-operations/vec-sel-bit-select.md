# AltiVec bit select: `vec_sel`

AltiVec intrinsics, `std::arch::powerpc` and `powerpc64`. Nightly-only: `stdarch_powerpc`.

## `vec_sel`

```rust
/// Vector Select
///
/// ## Purpose
/// Returns a vector selecting bits from two source vectors depending on the corresponding
/// bit values of a third source vector.
///
/// ## Result value
/// Each bit of r has the value of the corresponding bit of a if the corresponding
/// bit of c is 0. Otherwise, the bit of r has the value of the corresponding bit of b.
#[target_feature(enable = "altivec")]
pub unsafe fn vec_sel<T, U>(a: T, b: T, c: U) -> T
where
    T: VectorSel<U>,;
```

Source: [`altivec.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/powerpc/altivec.rs#L4345).
