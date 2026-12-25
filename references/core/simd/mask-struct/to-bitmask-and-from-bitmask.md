# `Mask`: `to_bitmask` and `from_bitmask`

## `to_bitmask`

```rust
#[must_use = "method returns a new integer and does not mutate the original value"]
pub fn to_bitmask(self) -> u64
```

`impl<T, const N: usize> Mask<T, N> where T: MaskElement`. Nightly-only: `portable_simd`.

Creates a bitmask from a mask.

Each bit is set if the corresponding element in the mask is `true`.

## `from_bitmask`

```rust
#[must_use = "method returns a new mask and does not mutate the original value"]
pub fn from_bitmask(bitmask: u64) -> Self
```

`impl<T, const N: usize> Mask<T, N> where T: MaskElement`. Nightly-only: `portable_simd`.

Creates a mask from a bitmask.

For each bit, if it is set, the corresponding element in the mask is set to `true`.
If the mask contains more than 64 elements, the remainder are set to `false`.

Source: [`masks.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/masks.rs#L302).
