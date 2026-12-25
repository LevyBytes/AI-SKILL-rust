# `Simd`: `from_array`, `to_array`, `as_array` and `as_mut_array`

## `from_array`

```rust
pub const fn from_array(array: [T; N]) -> Self
```

`impl<T, const N: usize> Simd<T, N> where T: SimdElement`. Nightly-only: `portable_simd`.

Converts an array to a SIMD vector.

## `to_array`

```rust
pub const fn to_array(self) -> [T; N]
```

`impl<T, const N: usize> Simd<T, N> where T: SimdElement`. Nightly-only: `portable_simd`.

Converts a SIMD vector to an array.

## `as_array`

```rust
pub const fn as_array(&self) -> &[T; N]
```

`impl<T, const N: usize> Simd<T, N> where T: SimdElement`. Nightly-only: `portable_simd`.

Returns an array reference containing the entire SIMD vector.

### Examples

```rust
# #![feature(portable_simd)]
# use core::simd::{Simd, u64x4};
let v: u64x4 = Simd::from_array([0, 1, 2, 3]);
assert_eq!(v.as_array(), &[0, 1, 2, 3]);
```

## `as_mut_array`

```rust
pub const fn as_mut_array(&mut self) -> &mut [T; N]
```

`impl<T, const N: usize> Simd<T, N> where T: SimdElement`. Nightly-only: `portable_simd`.

Returns a mutable array reference containing the entire SIMD vector.

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/vector.rs#L231).
