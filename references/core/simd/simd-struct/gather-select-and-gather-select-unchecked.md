# `Simd`: masked gathering with `gather_select` and `gather_select_unchecked`

## `gather_select`

```rust
#[must_use]
pub fn gather_select(
    slice: &[T],
    enable: Mask<isize, N>,
    idxs: Simd<usize, N>,
    or: Self,
) -> Self
```

`impl<T, const N: usize> Simd<T, N> where T: SimdElement`. Nightly-only: `portable_simd`.

Reads from indices in `slice` to construct a SIMD vector.
The mask `enable`s all `true` indices and disables all `false` indices.
If an index is disabled or is out-of-bounds, the element is selected from the `or` vector.

### Examples

```rust
# #![feature(portable_simd)]
# use core::simd::{Simd, Mask};
let vec: Vec<i32> = vec![10, 11, 12, 13, 14, 15, 16, 17, 18];
let idxs = Simd::from_array([9, 3, 0, 5]); // Includes an out-of-bounds index
let alt = Simd::from_array([-5, -4, -3, -2]);
let enable = Mask::from_array([true, true, true, false]); // Includes a masked element

let result = Simd::gather_select(&vec, enable, idxs, alt);
assert_eq!(result, Simd::from_array([-5, 13, 10, -2]));
```

## `gather_select_unchecked`

```rust
#[must_use]
pub unsafe fn gather_select_unchecked(
    slice: &[T],
    enable: Mask<isize, N>,
    idxs: Simd<usize, N>,
    or: Self,
) -> Self
```

`impl<T, const N: usize> Simd<T, N> where T: SimdElement`. Nightly-only: `portable_simd`.

Reads from indices in `slice` to construct a SIMD vector.
The mask `enable`s all `true` indices and disables all `false` indices.
If an index is disabled, the element is selected from the `or` vector.

### Safety

Calling this function with an `enable`d out-of-bounds index is *[undefined behavior](../../../language/unsafety/behavior-considered-undefined.md)*
even if the resulting value is not used.

### Examples

```rust
# #![feature(portable_simd)]
# #[cfg(feature = "as_crate")] use core_simd::simd;
# #[cfg(not(feature = "as_crate"))] use core::simd;
# use simd::{Simd, cmp::SimdPartialOrd, Mask};
let vec: Vec<i32> = vec![10, 11, 12, 13, 14, 15, 16, 17, 18];
let idxs = Simd::from_array([9, 3, 0, 5]); // Includes an out-of-bounds index
let alt = Simd::from_array([-5, -4, -3, -2]);
let enable = Mask::from_array([true, true, true, false]); // Includes a masked element
// If this mask was used to gather, it would be unsound. Let's fix that.
let enable = enable & idxs.simd_lt(Simd::splat(vec.len()));

// The out-of-bounds index has been masked, so it's safe to gather now.
let result = unsafe { Simd::gather_select_unchecked(&vec, enable, idxs, alt) };
assert_eq!(result, Simd::from_array([-5, 13, 10, -2]));
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/vector.rs#L526).
