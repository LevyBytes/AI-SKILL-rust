# `Simd`: `gather_or` and `gather_or_default`

## `gather_or`

```rust
#[must_use]
pub fn gather_or(slice: &[T], idxs: Simd<usize, N>, or: Self) -> Self
```

`impl<T, const N: usize> Simd<T, N> where T: SimdElement`. Nightly-only: `portable_simd`.

Reads from potentially discontiguous indices in `slice` to construct a SIMD vector.
If an index is out-of-bounds, the element is instead selected from the `or` vector.

### Examples

```rust
# #![feature(portable_simd)]
# use core::simd::Simd;
let vec: Vec<i32> = vec![10, 11, 12, 13, 14, 15, 16, 17, 18];
let idxs = Simd::from_array([9, 3, 0, 5]);  // Note the index that is out-of-bounds
let alt = Simd::from_array([-5, -4, -3, -2]);

let result = Simd::gather_or(&vec, idxs, alt);
assert_eq!(result, Simd::from_array([-5, 13, 10, 15]));
```

## `gather_or_default`

```rust
#[must_use]
pub fn gather_or_default(slice: &[T], idxs: Simd<usize, N>) -> Self
where
    T: Default,
```

`impl<T, const N: usize> Simd<T, N> where T: SimdElement`. Nightly-only: `portable_simd`.

Reads from indices in `slice` to construct a SIMD vector.
If an index is out-of-bounds, the element is set to the default given by `T: Default`.

### Examples

```rust
# #![feature(portable_simd)]
# use core::simd::Simd;
let vec: Vec<i32> = vec![10, 11, 12, 13, 14, 15, 16, 17, 18];
let idxs = Simd::from_array([9, 3, 0, 5]);  // Note the index that is out-of-bounds

let result = Simd::gather_or_default(&vec, idxs);
assert_eq!(result, Simd::from_array([0, 13, 10, 15]));
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/vector.rs#L482).
