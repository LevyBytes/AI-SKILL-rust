# `Mask`: `any` and `all`

## `any`

```rust
#[must_use = "method returns a new bool and does not mutate the original value"]
pub fn any(self) -> bool
```

`impl<T, const N: usize> Mask<T, N> where T: MaskElement`. Nightly-only: `portable_simd`.

Returns true if any element is set, or false otherwise.

## `all`

```rust
#[must_use = "method returns a new bool and does not mutate the original value"]
pub fn all(self) -> bool
```

`impl<T, const N: usize> Mask<T, N> where T: MaskElement`. Nightly-only: `portable_simd`.

Returns true if all elements are set, or false otherwise.

Source: [`masks.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/masks.rs#L284).
