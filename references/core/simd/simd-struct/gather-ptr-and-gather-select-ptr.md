# `Simd`: gathering through pointers with `gather_ptr` and `gather_select_ptr`

## `gather_ptr`

```rust
#[must_use]
pub unsafe fn gather_ptr(source: Simd<*const T, N>) -> Self
where
    T: Default,
```

`impl<T, const N: usize> Simd<T, N> where T: SimdElement`. Nightly-only: `portable_simd`.

Reads elementwise from pointers into a SIMD vector.

### Safety

Each read must satisfy the same conditions as [`core::ptr::read`](../../ptr/read-function.md).

### Example

```rust
# #![feature(portable_simd)]
# #[cfg(feature = "as_crate")] use core_simd::simd;
# #[cfg(not(feature = "as_crate"))] use core::simd;
# use simd::prelude::*;
let values = [6, 2, 4, 9];
let offsets = Simd::from_array([1, 0, 0, 3]);
let source = Simd::splat(values.as_ptr()).wrapping_add(offsets);
let gathered = unsafe { Simd::gather_ptr(source) };
assert_eq!(gathered, Simd::from_array([2, 6, 6, 9]));
```

## `gather_select_ptr`

```rust
#[must_use]
pub unsafe fn gather_select_ptr(
    source: Simd<*const T, N>,
    enable: Mask<isize, N>,
    or: Self,
) -> Self
```

`impl<T, const N: usize> Simd<T, N> where T: SimdElement`. Nightly-only: `portable_simd`.

Conditionally read elementwise from pointers into a SIMD vector.
The mask `enable`s all `true` pointers and disables all `false` pointers.
If a pointer is disabled, the element is selected from the `or` vector,
and no read is performed.

### Safety

Enabled elements must satisfy the same conditions as [`core::ptr::read`](../../ptr/read-function.md).

### Example

```rust
# #![feature(portable_simd)]
# #[cfg(feature = "as_crate")] use core_simd::simd;
# #[cfg(not(feature = "as_crate"))] use core::simd;
# use simd::prelude::*;
let values = [6, 2, 4, 9];
let enable = Mask::from_array([true, true, false, true]);
let offsets = Simd::from_array([1, 0, 0, 3]);
let source = Simd::splat(values.as_ptr()).wrapping_add(offsets);
let gathered = unsafe { Simd::gather_select_ptr(source, enable, Simd::splat(0)) };
assert_eq!(gathered, Simd::from_array([2, 6, 0, 9]));
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/vector.rs#L601).
