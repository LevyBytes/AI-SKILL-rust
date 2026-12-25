# `Simd`: shifting with `shift_elements_left` and `shift_elements_right`

## `shift_elements_left`

```rust
#[must_use = "method returns a new vector and does not mutate the original inputs"]
pub fn shift_elements_left<const OFFSET: usize>(self, padding: T) -> Self
```

`impl<T, const N: usize> Simd<T, N> where T: SimdElement`. Nightly-only: `portable_simd`.

Shifts the vector elements to the left by `OFFSET`, filling in with
`padding` from the right.

```rust
# #![feature(portable_simd)]
# #[cfg(feature = "as_crate")] use core_simd::simd::Simd;
# #[cfg(not(feature = "as_crate"))] use core::simd::Simd;
let a = Simd::from_array([0, 1, 2, 3]);
let x = a.shift_elements_left::<3>(255);
assert_eq!(x.to_array(), [3, 255, 255, 255]);

let y = a.shift_elements_left::<7>(255);
assert_eq!(y.to_array(), [255, 255, 255, 255]);
```

## `shift_elements_right`

```rust
#[must_use = "method returns a new vector and does not mutate the original inputs"]
pub fn shift_elements_right<const OFFSET: usize>(self, padding: T) -> Self
```

`impl<T, const N: usize> Simd<T, N> where T: SimdElement`. Nightly-only: `portable_simd`.

Shifts the vector elements to the right by `OFFSET`, filling in with
`padding` from the left.

```rust
# #![feature(portable_simd)]
# #[cfg(feature = "as_crate")] use core_simd::simd::Simd;
# #[cfg(not(feature = "as_crate"))] use core::simd::Simd;
let a = Simd::from_array([0, 1, 2, 3]);
let x = a.shift_elements_right::<3>(255);
assert_eq!(x.to_array(), [255, 255, 255, 0]);

let y = a.shift_elements_right::<7>(255);
assert_eq!(y.to_array(), [255, 255, 255, 255]);
```

Source: [`swizzle.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/swizzle.rs#L292).
