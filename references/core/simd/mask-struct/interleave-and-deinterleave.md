# `Mask`: `interleave` and `deinterleave`

## `interleave`

```rust
#[must_use = "method returns a new vector and does not mutate the original inputs"]
pub fn interleave(self, other: Self) -> (Self, Self)
```

`impl<T, const N: usize> Mask<T, N> where T: MaskElement`. Nightly-only: `portable_simd`.

Interleave two masks.

The resulting masks contain elements taken alternatively from `self` and `other`, first
filling the first result, and then the second.

The reverse of this operation is [`Mask::deinterleave`](#deinterleave).

```rust
# #![feature(portable_simd)]
# #[cfg(feature = "as_crate")] use core_simd::simd;
# #[cfg(not(feature = "as_crate"))] use core::simd;
# use simd::mask32x4;
let a = mask32x4::from_array([false, true, false, true]);
let b = mask32x4::from_array([false, false, true, true]);
let (x, y) = a.interleave(b);
assert_eq!(x.to_array(), [false, false, true, false]);
assert_eq!(y.to_array(), [false, true, true, true]);
```

## `deinterleave`

```rust
#[must_use = "method returns a new vector and does not mutate the original inputs"]
pub fn deinterleave(self, other: Self) -> (Self, Self)
```

`impl<T, const N: usize> Mask<T, N> where T: MaskElement`. Nightly-only: `portable_simd`.

Deinterleave two masks.

The first result takes every other element of `self` and then `other`, starting with
the first element.

The second result takes every other element of `self` and then `other`, starting with
the second element.

The reverse of this operation is [`Mask::interleave`](#interleave).

```rust
# #![feature(portable_simd)]
# #[cfg(feature = "as_crate")] use core_simd::simd;
# #[cfg(not(feature = "as_crate"))] use core::simd;
# use simd::mask32x4;
let a = mask32x4::from_array([false, true, false, true]);
let b = mask32x4::from_array([false, false, true, true]);
let (x, y) = a.deinterleave(b);
assert_eq!(x.to_array(), [false, false, false, true]);
assert_eq!(y.to_array(), [true, true, false, true]);
```

Source: [`swizzle.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/swizzle.rs#L586).
