# `Simd`: rotating with `rotate_elements_left` and `rotate_elements_right`

## `rotate_elements_left`

```rust
#[must_use = "method returns a new vector and does not mutate the original inputs"]
pub fn rotate_elements_left<const OFFSET: usize>(self) -> Self
```

`impl<T, const N: usize> Simd<T, N> where T: SimdElement`. Nightly-only: `portable_simd`.

Rotates the vector such that the first `OFFSET` elements of the slice move to the end
while the last `self.len() - OFFSET` elements move to the front. After calling `rotate_elements_left`,
the element previously at index `OFFSET` will become the first element in the slice.

```rust
# #![feature(portable_simd)]
# #[cfg(feature = "as_crate")] use core_simd::simd::Simd;
# #[cfg(not(feature = "as_crate"))] use core::simd::Simd;
let a = Simd::from_array([0, 1, 2, 3]);
let x = a.rotate_elements_left::<3>();
assert_eq!(x.to_array(), [3, 0, 1, 2]);

let y = a.rotate_elements_left::<7>();
assert_eq!(y.to_array(), [3, 0, 1, 2]);
```

## `rotate_elements_right`

```rust
#[must_use = "method returns a new vector and does not mutate the original inputs"]
pub fn rotate_elements_right<const OFFSET: usize>(self) -> Self
```

`impl<T, const N: usize> Simd<T, N> where T: SimdElement`. Nightly-only: `portable_simd`.

Rotates the vector such that the first `self.len() - OFFSET` elements of the vector move to
the end while the last `OFFSET` elements move to the front. After calling `rotate_elements_right`,
the element previously at index `self.len() - OFFSET` will become the first element in the slice.

```rust
# #![feature(portable_simd)]
# #[cfg(feature = "as_crate")] use core_simd::simd::Simd;
# #[cfg(not(feature = "as_crate"))] use core::simd::Simd;
let a = Simd::from_array([0, 1, 2, 3]);
let x = a.rotate_elements_right::<3>();
assert_eq!(x.to_array(), [1, 2, 3, 0]);

let y = a.rotate_elements_right::<7>();
assert_eq!(y.to_array(), [1, 2, 3, 0]);
```

Source: [`swizzle.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/swizzle.rs#L223).
