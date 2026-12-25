# `Mask`: rotating with `rotate_elements_left` and `rotate_elements_right`

## `rotate_elements_left`

```rust
#[must_use = "method returns a new vector and does not mutate the original inputs"]
pub fn rotate_elements_left<const OFFSET: usize>(self) -> Self
```

`impl<T, const N: usize> Mask<T, N> where T: MaskElement`. Nightly-only: `portable_simd`.

Rotates the mask such that the first `OFFSET` elements of the slice move to the end
while the last `self.len() - OFFSET` elements move to the front. After calling `rotate_elements_left`,
the element previously at index `OFFSET` will become the first element in the slice.

## `rotate_elements_right`

```rust
#[must_use = "method returns a new vector and does not mutate the original inputs"]
pub fn rotate_elements_right<const OFFSET: usize>(self) -> Self
```

`impl<T, const N: usize> Mask<T, N> where T: MaskElement`. Nightly-only: `portable_simd`.

Rotates the mask such that the first `self.len() - OFFSET` elements of the mask move to
the end while the last `OFFSET` elements move to the front. After calling `rotate_elements_right`,
the element previously at index `self.len() - OFFSET` will become the first element in the slice.

Source: [`swizzle.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/swizzle.rs#L521).
