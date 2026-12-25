# `Simd`: masked loading with `load_select` and `load_select_or_default`

## `load_select`

```rust
#[must_use]
pub fn load_select(
    slice: &[T],
    enable: Mask<<T as SimdElement>::Mask, N>,
    or: Self,
) -> Self
```

`impl<T, const N: usize> Simd<T, N> where T: SimdElement`. Nightly-only: `portable_simd`.

Reads contiguous elements from `slice`. Each element is read from memory if its
corresponding element in `enable` is `true`.

When the element is disabled or out of bounds for the slice, that memory location
is not accessed and the corresponding value from `or` is passed through.

### Examples

```rust
# #![feature(portable_simd)]
# #[cfg(feature = "as_crate")] use core_simd::simd;
# #[cfg(not(feature = "as_crate"))] use core::simd;
# use simd::{Simd, Mask};
let vec: Vec<i32> = vec![10, 11, 12, 13, 14, 15, 16, 17, 18];
let enable = Mask::from_array([true, true, false, true]);
let or = Simd::from_array([-5, -4, -3, -2]);

let result = Simd::load_select(&vec, enable, or);
assert_eq!(result, Simd::from_array([10, 11, -3, 13]));
```

## `load_select_or_default`

```rust
#[must_use]
pub fn load_select_or_default(
    slice: &[T],
    enable: Mask<<T as SimdElement>::Mask, N>,
) -> Self
where
    T: Default,
```

`impl<T, const N: usize> Simd<T, N> where T: SimdElement`. Nightly-only: `portable_simd`.

Reads contiguous elements from `slice`. Each element is read from memory if its
corresponding element in `enable` is `true`.

When the element is disabled or out of bounds for the slice, that memory location
is not accessed and the default value for the element type is returned.

### Examples

```rust
# #![feature(portable_simd)]
# #[cfg(feature = "as_crate")] use core_simd::simd;
# #[cfg(not(feature = "as_crate"))] use core::simd;
# use simd::{Simd, Mask};
let vec: Vec<i32> = vec![10, 11, 12];
let enable = Mask::from_array([false, true, true, true]);

let result = Simd::load_select_or_default(&vec, enable);
assert_eq!(result, Simd::from_array([0, 11, 12, 0]));
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/vector.rs#L410).
