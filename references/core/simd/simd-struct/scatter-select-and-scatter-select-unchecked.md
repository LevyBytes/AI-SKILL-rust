# `Simd`: masked scattering with `scatter_select` and `scatter_select_unchecked`

## `scatter_select`

```rust
pub fn scatter_select(self, slice: &mut [T], enable: Mask<isize, N>, idxs: Simd<usize, N>)
```

`impl<T, const N: usize> Simd<T, N> where T: SimdElement`. Nightly-only: `portable_simd`.

Writes values from a SIMD vector to multiple potentially discontiguous indices in `slice`.
The mask `enable`s all `true` indices and disables all `false` indices.
If an enabled index is out-of-bounds, the write is suppressed without panicking.
If two enabled elements in the scattered vector would write to the same index,
only the last element is guaranteed to actually be written.

### Examples

```rust
# #![feature(portable_simd)]
# #[cfg(feature = "as_crate")] use core_simd::simd;
# #[cfg(not(feature = "as_crate"))] use core::simd;
# use simd::{Simd, Mask};
let mut vec: Vec<i32> = vec![10, 11, 12, 13, 14, 15, 16, 17, 18];
let idxs = Simd::from_array([9, 3, 0, 0]); // Includes an out-of-bounds index
let vals = Simd::from_array([-27, 82, -41, 124]);
let enable = Mask::from_array([true, true, true, false]); // Includes a masked element

vals.scatter_select(&mut vec, enable, idxs); // The last write is masked, thus omitted.
assert_eq!(vec, vec![-41, 11, 12, 82, 14, 15, 16, 17, 18]);
```

## `scatter_select_unchecked`

```rust
pub unsafe fn scatter_select_unchecked(
    self,
    slice: &mut [T],
    enable: Mask<isize, N>,
    idxs: Simd<usize, N>,
)
```

`impl<T, const N: usize> Simd<T, N> where T: SimdElement`. Nightly-only: `portable_simd`.

Writes values from a SIMD vector to multiple potentially discontiguous indices in `slice`.
The mask `enable`s all `true` indices and disables all `false` indices.
If two enabled elements in the scattered vector would write to the same index,
only the last element is guaranteed to actually be written.

### Safety

Calling this function with an enabled out-of-bounds index is *[undefined behavior](../../../language/unsafety/behavior-considered-undefined.md)*,
and may lead to memory corruption.

### Examples

```rust
# #![feature(portable_simd)]
# #[cfg(feature = "as_crate")] use core_simd::simd;
# #[cfg(not(feature = "as_crate"))] use core::simd;
# use simd::{Simd, cmp::SimdPartialOrd, Mask};
let mut vec: Vec<i32> = vec![10, 11, 12, 13, 14, 15, 16, 17, 18];
let idxs = Simd::from_array([9, 3, 0, 0]);
let vals = Simd::from_array([-27, 82, -41, 124]);
let enable = Mask::from_array([true, true, true, false]); // Masks the final index
// If this mask was used to scatter, it would be unsound. Let's fix that.
let enable = enable & idxs.simd_lt(Simd::splat(vec.len()));

// We have masked the OOB index, so it's safe to scatter now.
unsafe { vals.scatter_select_unchecked(&mut vec, enable, idxs); }
// The second write to index 0 was masked, thus omitted.
assert_eq!(vec, vec![-41, 11, 12, 82, 14, 15, 16, 17, 18]);
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/vector.rs#L763).
