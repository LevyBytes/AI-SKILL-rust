# `Simd`: `len` and `LEN`

## `len`

```rust
pub const fn len(&self) -> usize
```

`impl<T, const N: usize> Simd<T, N> where T: SimdElement`. Nightly-only: `portable_simd`.

Returns the number of elements in this SIMD vector.

### Examples

```rust
# #![feature(portable_simd)]
# #[cfg(feature = "as_crate")] use core_simd::simd;
# #[cfg(not(feature = "as_crate"))] use core::simd;
# use simd::u32x4;
let v = u32x4::splat(0);
assert_eq!(v.len(), 4);
```

## `LEN`

```rust
pub const LEN: usize = N
```

`impl<T, const N: usize> Simd<T, N> where T: SimdElement`. Nightly-only: `portable_simd`.

Number of elements in this vector.

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/vector.rs#L133).
