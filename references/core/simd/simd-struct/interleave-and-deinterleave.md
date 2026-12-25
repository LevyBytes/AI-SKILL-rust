# `Simd`: `interleave` and `deinterleave`

## `interleave`

```rust
#[must_use = "method returns a new vector and does not mutate the original inputs"]
pub fn interleave(self, other: Self) -> (Self, Self)
```

`impl<T, const N: usize> Simd<T, N> where T: SimdElement`. Nightly-only: `portable_simd`.

Interleave two vectors.

The resulting vectors contain elements taken alternatively from `self` and `other`, first
filling the first result, and then the second.

The reverse of this operation is [`Simd::deinterleave`](#deinterleave).

```rust
# #![feature(portable_simd)]
# use core::simd::Simd;
let a = Simd::from_array([0, 1, 2, 3]);
let b = Simd::from_array([4, 5, 6, 7]);
let (x, y) = a.interleave(b);
assert_eq!(x.to_array(), [0, 4, 1, 5]);
assert_eq!(y.to_array(), [2, 6, 3, 7]);
```

## `deinterleave`

```rust
#[must_use = "method returns a new vector and does not mutate the original inputs"]
pub fn deinterleave(self, other: Self) -> (Self, Self)
```

`impl<T, const N: usize> Simd<T, N> where T: SimdElement`. Nightly-only: `portable_simd`.

Deinterleave two vectors.

The first result takes every other element of `self` and then `other`, starting with
the first element.

The second result takes every other element of `self` and then `other`, starting with
the second element.

The reverse of this operation is [`Simd::interleave`](#interleave).

```rust
# #![feature(portable_simd)]
# #[cfg(feature = "as_crate")] use core_simd::simd;
# #[cfg(not(feature = "as_crate"))] use core::simd;
# use simd::Simd;
let a = Simd::from_array([0, 4, 1, 5]);
let b = Simd::from_array([2, 6, 3, 7]);
let (x, y) = a.deinterleave(b);
assert_eq!(x.to_array(), [0, 1, 2, 3]);
assert_eq!(y.to_array(), [4, 5, 6, 7]);
```

Source: [`swizzle.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/swizzle.rs#L361).
