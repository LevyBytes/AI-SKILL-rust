# `Mask`: converting with `from_array` and `to_array`

## `from_array`

```rust
pub fn from_array(array: [bool; N]) -> Self
```

`impl<T, const N: usize> Mask<T, N> where T: MaskElement`. Nightly-only: `portable_simd`.

Converts an array of bools to a SIMD mask.

## `to_array`

```rust
pub fn to_array(self) -> [bool; N]
```

`impl<T, const N: usize> Mask<T, N> where T: MaskElement`. Nightly-only: `portable_simd`.

Converts a SIMD mask to an array of bools.

Source: [`masks.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/masks.rs#L157).
