# `Mask`: shifting with `shift_elements_left` and `shift_elements_right`

## `shift_elements_left`

```rust
#[must_use = "method returns a new mask and does not mutate the original inputs"]
pub fn shift_elements_left<const OFFSET: usize>(self, padding: bool) -> Self
```

`impl<T, const N: usize> Mask<T, N> where T: MaskElement`. Nightly-only: `portable_simd`.

Shifts the mask elements to the left by `OFFSET`, filling in with
`padding` from the right.

## `shift_elements_right`

```rust
#[must_use = "method returns a new mask and does not mutate the original inputs"]
pub fn shift_elements_right<const OFFSET: usize>(self, padding: bool) -> Self
```

`impl<T, const N: usize> Mask<T, N> where T: MaskElement`. Nightly-only: `portable_simd`.

Shifts the mask elements to the right by `OFFSET`, filling in with
`padding` from the left.

Source: [`swizzle.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/swizzle.rs#L540).
