# `Simd`: `from_slice` and `copy_to_slice`

## `from_slice`

```rust
#[must_use]
pub const fn from_slice(slice: &[T]) -> Self
```

`impl<T, const N: usize> Simd<T, N> where T: SimdElement`. Nightly-only: `portable_simd`.

Converts a slice to a SIMD vector containing `slice[..N]`.

### Panics

Panics if the slice's length is less than the vector's `Simd::N`.
Use `load_or_default` for an alternative that does not panic.

### Example

```rust
# #![feature(portable_simd)]
# use core::simd::u32x4;
let source = vec![1, 2, 3, 4, 5, 6];
let v = u32x4::from_slice(&source);
assert_eq!(v.as_array(), &[1, 2, 3, 4]);
```

## `copy_to_slice`

```rust
pub const fn copy_to_slice(self, slice: &mut [T])
```

`impl<T, const N: usize> Simd<T, N> where T: SimdElement`. Nightly-only: `portable_simd`.

Writes a SIMD vector to the first `N` elements of a slice.

### Panics

Panics if the slice's length is less than the vector's `Simd::N`.

### Example

```rust
# #![feature(portable_simd)]
# #[cfg(feature = "as_crate")] use core_simd::simd;
# #[cfg(not(feature = "as_crate"))] use core::simd;
# use simd::u32x4;
let mut dest = vec![0; 6];
let v = u32x4::from_array([1, 2, 3, 4]);
v.copy_to_slice(&mut dest);
assert_eq!(&dest, &[1, 2, 3, 4, 0, 0]);
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/vector.rs#L278).
