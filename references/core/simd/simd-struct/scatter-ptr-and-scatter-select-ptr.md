# `Simd`: scattering through pointers with `scatter_ptr` and `scatter_select_ptr`

## `scatter_ptr`

```rust
pub unsafe fn scatter_ptr(self, dest: Simd<*mut T, N>)
```

`impl<T, const N: usize> Simd<T, N> where T: SimdElement`. Nightly-only: `portable_simd`.

Writes pointers elementwise into a SIMD vector.

### Safety

Each write must satisfy the same conditions as [`core::ptr::write`](../../ptr/write-function.md).

### Example

```rust
# #![feature(portable_simd)]
# #[cfg(feature = "as_crate")] use core_simd::simd;
# #[cfg(not(feature = "as_crate"))] use core::simd;
# use simd::{Simd, ptr::SimdMutPtr};
let mut values = [0; 4];
let offset = Simd::from_array([3, 2, 1, 0]);
let ptrs = Simd::splat(values.as_mut_ptr()).wrapping_add(offset);
unsafe { Simd::from_array([6, 3, 5, 7]).scatter_ptr(ptrs); }
assert_eq!(values, [7, 5, 3, 6]);
```

## `scatter_select_ptr`

```rust
pub unsafe fn scatter_select_ptr(self, dest: Simd<*mut T, N>, enable: Mask<isize, N>)
```

`impl<T, const N: usize> Simd<T, N> where T: SimdElement`. Nightly-only: `portable_simd`.

Conditionally write pointers elementwise into a SIMD vector.
The mask `enable`s all `true` pointers and disables all `false` pointers.
If a pointer is disabled, the write to its pointee is skipped.

### Safety

Enabled pointers must satisfy the same conditions as [`core::ptr::write`](../../ptr/write-function.md).

### Example

```rust
# #![feature(portable_simd)]
# #[cfg(feature = "as_crate")] use core_simd::simd;
# #[cfg(not(feature = "as_crate"))] use core::simd;
# use simd::{Mask, Simd, ptr::SimdMutPtr};
let mut values = [0; 4];
let offset = Simd::from_array([3, 2, 1, 0]);
let ptrs = Simd::splat(values.as_mut_ptr()).wrapping_add(offset);
let enable = Mask::from_array([true, true, false, false]);
unsafe { Simd::from_array([6, 3, 5, 7]).scatter_select_ptr(ptrs, enable); }
assert_eq!(values, [0, 0, 3, 6]);
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/vector.rs#L847).
