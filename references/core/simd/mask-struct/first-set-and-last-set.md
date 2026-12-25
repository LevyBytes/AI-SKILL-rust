# `Mask`: `first_set` and `last_set`

## `first_set`

```rust
#[must_use = "method returns the index and does not mutate the original value"]
pub fn first_set(self) -> Option<usize>
```

`impl<T, const N: usize> Mask<T, N> where T: MaskElement`. Nightly-only: `portable_simd`.

Finds the index of the first set element.

```rust
# #![feature(portable_simd)]
# #[cfg(feature = "as_crate")] use core_simd::simd;
# #[cfg(not(feature = "as_crate"))] use core::simd;
# use simd::mask32x8;
assert_eq!(mask32x8::splat(false).first_set(), None);
assert_eq!(mask32x8::splat(true).first_set(), Some(0));

let mask = mask32x8::from_array([false, true, false, false, true, false, false, true]);
assert_eq!(mask.first_set(), Some(1));
```

## `last_set`

```rust
#[must_use = "method returns the index and does not mutate the original value"]
pub fn last_set(self) -> Option<usize>
```

`impl<T, const N: usize> Mask<T, N> where T: MaskElement`. Nightly-only: `portable_simd`.

Finds the index of the last set element.

```rust
# #![feature(portable_simd)]
# #[cfg(feature = "as_crate")] use core_simd::simd;
# #[cfg(not(feature = "as_crate"))] use core::simd;
# use simd::mask32x8;
assert_eq!(mask32x8::splat(false).last_set(), None);
assert_eq!(mask32x8::splat(true).last_set(), Some(7));

let mask = mask32x8::from_array([false, true, false, false, true, false, true, false]);
assert_eq!(mask.last_set(), Some(6));
```

Source: [`masks.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/masks.rs#L364).
