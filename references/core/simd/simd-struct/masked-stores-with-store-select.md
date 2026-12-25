# `Simd`: `store_select`, `store_select_unchecked` and `store_select_ptr`

## `store_select`

```rust
pub fn store_select(self, slice: &mut [T], enable: Mask<<T as SimdElement>::Mask, N>)
```

`impl<T, const N: usize> Simd<T, N> where T: SimdElement`. Nightly-only: `portable_simd`.

Conditionally write contiguous elements to `slice`. The `enable` mask controls
which elements are written, as long as they're in-bounds of the `slice`.
If the element is disabled or out of bounds, no memory access to that location
is made.

### Examples

```rust
# #![feature(portable_simd)]
# #[cfg(feature = "as_crate")] use core_simd::simd;
# #[cfg(not(feature = "as_crate"))] use core::simd;
# use simd::{Simd, Mask};
let mut arr = [0i32; 4];
let write = Simd::from_array([-5, -4, -3, -2]);
let enable = Mask::from_array([false, true, true, true]);

write.store_select(&mut arr[..3], enable);
assert_eq!(arr, [0, -4, -3, 0]);
```

## `store_select_unchecked`

```rust
pub unsafe fn store_select_unchecked(
    self,
    slice: &mut [T],
    enable: Mask<<T as SimdElement>::Mask, N>,
)
```

`impl<T, const N: usize> Simd<T, N> where T: SimdElement`. Nightly-only: `portable_simd`.

Conditionally write contiguous elements to `slice`. The `enable` mask controls
which elements are written.

### Safety

Every enabled element must be in bounds for the `slice`.

### Examples

```rust
# #![feature(portable_simd)]
# #[cfg(feature = "as_crate")] use core_simd::simd;
# #[cfg(not(feature = "as_crate"))] use core::simd;
# use simd::{Simd, Mask};
let mut arr = [0i32; 4];
let write = Simd::from_array([-5, -4, -3, -2]);
let enable = Mask::from_array([false, true, true, true]);

unsafe { write.store_select_unchecked(&mut arr, enable) };
assert_eq!(arr, [0, -4, -3, -2]);
```

## `store_select_ptr`

```rust
pub unsafe fn store_select_ptr(
    self,
    ptr: *mut T,
    enable: Mask<<T as SimdElement>::Mask, N>,
)
```

`impl<T, const N: usize> Simd<T, N> where T: SimdElement`. Nightly-only: `portable_simd`.

Conditionally write contiguous elements starting from `ptr`.
The `enable` mask controls which elements are written.
When disabled, the memory location corresponding to that element is not accessed.

### Safety

Memory addresses for element are calculated [`pointer::wrapping_offset`](../../primitive-types/pointer-type/arithmetic/wrapping-offset-and-wrapping-byte-offset-on-const.md#wrapping_offset) and
each enabled element must satisfy the same conditions as [`core::ptr::write`](../../ptr/write-function.md).

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/vector.rs#L663).
