# VSX merge of even or odd elements: `vec_mergee` and `vec_mergeo`

VSX intrinsics, `std::arch::powerpc` and `powerpc64`. Nightly-only: `stdarch_powerpc`.

## `vec_mergee`

```rust
/// Vector Merge Even
///
/// ## Purpose
/// Merges the even-numbered values from two vectors.
///
/// ## Result value
/// The even-numbered elements of a are stored into the even-numbered elements of r.
/// The even-numbered elements of b are stored into the odd-numbered elements of r.
#[target_feature(enable = "altivec")]
pub unsafe fn vec_mergee<T>(a: T, b: T) -> T
where
    T: VectorMergeEo,;
```

## `vec_mergeo`

```rust
/// Vector Merge Odd
///
/// ## Purpose
/// Merges the odd-numbered values from two vectors.
///
/// ## Result value
/// The odd-numbered elements of a are stored into the even-numbered elements of r.
/// The odd-numbered elements of b are stored into the odd-numbered elements of r.
#[target_feature(enable = "altivec")]
pub unsafe fn vec_mergeo<T>(a: T, b: T) -> T
where
    T: VectorMergeEo,;
```

Source: [`vsx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/powerpc/vsx.rs#L200).
