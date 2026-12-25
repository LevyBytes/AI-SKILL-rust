# `Simd`: `load_or` and `load_or_default`

## `load_or`

```rust
#[must_use]
pub fn load_or(slice: &[T], or: Self) -> Self
```

`impl<T, const N: usize> Simd<T, N> where T: SimdElement`. Nightly-only: `portable_simd`.

Reads contiguous elements from `slice`. Elements are read so long as they're in-bounds for
the `slice`. Otherwise, the corresponding value from `or` is passed through.

### Examples

```rust
# #![feature(portable_simd)]
# #[cfg(feature = "as_crate")] use core_simd::simd;
# #[cfg(not(feature = "as_crate"))] use core::simd;
# use simd::Simd;
let vec: Vec<i32> = vec![10, 11];
let or = Simd::from_array([-5, -4, -3, -2]);

let result = Simd::load_or(&vec, or);
assert_eq!(result, Simd::from_array([10, 11, -3, -2]));
```

## `load_or_default`

```rust
#[must_use]
pub fn load_or_default(slice: &[T]) -> Self
where
    T: Default,
```

`impl<T, const N: usize> Simd<T, N> where T: SimdElement`. Nightly-only: `portable_simd`.

Reads contiguous elements from `slice`. Elements are read so long as they're in-bounds for
the `slice`. Otherwise, the default value for the element type is returned.

### Examples

```rust
# #![feature(portable_simd)]
# #[cfg(feature = "as_crate")] use core_simd::simd;
# #[cfg(not(feature = "as_crate"))] use core::simd;
# use simd::Simd;
let vec: Vec<i32> = vec![10, 11];

let result = Simd::<i32, 4>::load_or_default(&vec);
assert_eq!(result, Simd::from_array([10, 11, 0, 0]));
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/vector.rs#L358).
